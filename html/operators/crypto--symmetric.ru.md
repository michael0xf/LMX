# Симметричные шифры

Симметричные шифры — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Симметричное шифрование использует общий секретный ключ. Выберите алгоритм и режим, подготовьте ключ и IV или nonce, затем обработайте данные. Потоковые варианты принимают данные частями; финализация завершает состояние выбранного режима.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L26165) | Шифрование, хеширование, обмен ключами и цифровые подписи. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`crypto\crypto_chacha20_djb`](../../docs/core_catalog/bindings/crypto.lm2#L26666)

  ChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 8-byte и счетчик блоков 64-bit. Нулевой plain_text запрашивает необработанный stream.

  **Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

  **Форма вызова [`crypto_chacha20_djb`](../../docs/core_catalog/bindings/crypto.lm2#L26666):**

  ```lm2
  crypto\monocypher\crypto_chacha20_djb(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

  </details>

  **Реализация C:** [monocypher.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-220)

  Источник: [monocypher.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-220) · [monocypher.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-256) · [Адаптер LMX: crypto.lm2:26645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26645)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_de3740ee022f0358).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:256 (monocypher: crypto_chacha20_djb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-256) · [Адаптер LMX: crypto.lm2:26645](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26645)

- [`crypto\crypto_chacha20_h`](../../docs/core_catalog/bindings/crypto.lm2#L26964)

  HChaCha20 получает выходной byte 32 из байтового ключа 32 и входного byte 16. Реализация XChaCha20 использует его для получения подраздела перед вызовом ChaCha20.

  **Результат:** Нет return value C; результат записывается в out.

  **Форма вызова [`crypto_chacha20_h`](../../docs/core_catalog/bindings/crypto.lm2#L26964):**

  ```lm2
  crypto\monocypher\crypto_chacha20_h(input_out input_key input_in)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это специализированная конструкция, а не хеш общего назначения. См. [официальный раздел использования HChaCha20](https://monocypher.org/manual/chacha20), чтобы узнать об использовании по назначению.

  </details>

  **Реализация C:** [monocypher.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-205)

  Источник: [monocypher.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-288) · [monocypher.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_3ad2ad99796abd31).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:250 (monocypher: crypto_chacha20_h)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-250) · [Адаптер LMX: crypto.lm2:26954](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26954)

- [`crypto\crypto_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L26640)

  ChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 12-byte и счетчик блоков 32-bit. Нулевой plain_text запрашивает необработанный stream.

  **Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

  **Форма вызова [`crypto_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L26640):**

  ```lm2
  crypto\monocypher\crypto_chacha20_ietf(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

  </details>

  **Реализация C:** [monocypher.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-279)

  Источник: [monocypher.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-279) · [monocypher.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-262) · [Адаптер LMX: crypto.lm2:26619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26619)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_bfa8ba0694e99bdb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:262 (monocypher: crypto_chacha20_ietf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-262) · [Адаптер LMX: crypto.lm2:26619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26619)

- [`crypto\crypto_chacha20_x`](../../docs/core_catalog/bindings/crypto.lm2#L26692)

  XChaCha20 преобразует текст XOR с помощью stream, полученного из ключа/одноразового номера. Эта же операция расшифровывает его. В этом варианте используется одноразовый номер 24-byte и счетчик блоков 64-bit. Нулевой plain_text запрашивает необработанный stream.

  **Результат:** Следующий счетчик блока: начальный ctr плюс ceil(text_size / 64), в объявленном unsigned type счетчика. Это не результат аутентификации.

  **Форма вызова [`crypto_chacha20_x`](../../docs/core_catalog/bindings/crypto.lm2#L26692):**

  ```lm2
  crypto\monocypher\crypto_chacha20_x(input_cipher_text input_plain_text input_text_size input_key input_nonce input_ctr)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сохраненный заголовок идентифицирует это как шифрование без аутентификации. В [официальном руководстве ChaCha20] (https://monocypher.org/manual/chacha20) объясняется выбор nonce, постепенное использование и аутентификация. Собственные buffer должны оставаться действительными для вызова.

  </details>

  **Реализация C:** [monocypher.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-288)

  Источник: [monocypher.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-288) · [monocypher.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-268) · [Адаптер LMX: crypto.lm2:26671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26671)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_013c815f79d9dcfb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:268 (monocypher: crypto_chacha20_x)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-268) · [Адаптер LMX: crypto.lm2:26671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26671)

- [`crypto\crypto_core_hchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L4230)

  **Форма вызова [`crypto_core_hchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L4230):**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20(input_out input_in input_k input_c)
  ```

  **Реализация C:** [core_hchacha20.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=ru#line-17)

  Источник: [crypto_core_hchacha20.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1f3b1bfa47d9649d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7170)

  **Форма вызова [`crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7170):**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_constbytes()
  ```

  **Реализация C:** [core_hchacha20.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=ru#line-90)

  Источник: [crypto_core_hchacha20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_206212b173409fff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175)

  **Форма вызова [`crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7175):**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_inputbytes()
  ```

  **Реализация C:** [core_hchacha20.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=ru#line-78)

  Источник: [crypto_core_hchacha20.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_549267bcd2933f29).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7180)

  **Форма вызова [`crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7180):**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_keybytes()
  ```

  **Реализация C:** [core_hchacha20.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=ru#line-84)

  Источник: [crypto_core_hchacha20.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f0894491ba821875).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7185)

  **Форма вызова [`crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7185):**

  ```lm2
  crypto\libsodium\crypto_core_hchacha20_outputbytes()
  ```

  **Реализация C:** [core_hchacha20.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhchacha20%2Fcore_hchacha20.c&lang=ru#line-72)

  Источник: [crypto_core_hchacha20.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hchacha20.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0d99c88e9a18b73a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20`](../../docs/core_catalog/bindings/crypto.lm2#L6014)

  ChaCha20 с одноразовым номером 64 и счетчиком 64, как это было изначально задумано.

  **Форма вызова [`crypto_stream_chacha20`](../../docs/core_catalog/bindings/crypto.lm2#L6014):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_chacha20.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-60)

  Источник: [crypto_stream_chacha20.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5993) · [crypto_stream_chacha20.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bc64b56d7f4d306c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L6024)

  **Форма вызова [`crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L6024):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_chacha20.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-126)

  Источник: [crypto_stream_chacha20.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-75) · [Адаптер LMX: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5993) · [stream_chacha20.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d7242f529a0e2c55).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8235)

  ChaCha20 с одноразовым номером 96 и счетчиком 32 (IETF)

  **Форма вызова [`crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8235):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_keybytes()
  ```

  <a id="worked-capi_04fb3d65982a0ea6"></a>
  **Пример на LMX · `crypto_stream_chacha20_ietf_keybytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_stream_chacha20_ietf_keybytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto\libsodium\crypto_stream_chacha20_ietf_keybytes()
      hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [stream_chacha20.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-44)

  Источник: [crypto_stream_chacha20.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-59) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789) · [crypto_stream_chacha20.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-63) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_04fb3d65982a0ea6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9003)

  **Форма вызова [`crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9003):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_keygen(input_k)
  ```

  **Реализация C:** [stream_chacha20.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-160)

  Источник: [crypto_stream_chacha20.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-93) · [Адаптер LMX: crypto.lm2:8998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8998) · [stream_chacha20.c:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f2bc6d32c93487a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8240)

  **Форма вызова [`crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8240):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_messagebytes_max()
  ```

  **Реализация C:** [stream_chacha20.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-54)

  Источник: [crypto_stream_chacha20.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c9e237a2e9300137).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8245)

  **Форма вызова [`crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8245):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_noncebytes()
  ```

  **Реализация C:** [stream_chacha20.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-49)

  Источник: [crypto_stream_chacha20.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-67) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_012e45976910afea).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4737)

  **Форма вызова [`crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4737):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_chacha20.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-149)

  Источник: [crypto_stream_chacha20.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-80) · [Адаптер LMX: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4637) · [stream_chacha20.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f2c83ecd18380a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4956)

  **Форма вызова [`crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4956):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_ietf_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **Реализация C:** [stream_chacha20.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-136)

  Источник: [crypto_stream_chacha20.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-86) · [Адаптер LMX: crypto.lm2:4939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4939) · [stream_chacha20.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6855d3d0f9239fd2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8250)

  **Форма вызова [`crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8250):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_keybytes()
  ```

  **Реализация C:** [stream_chacha20.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-28)

  Источник: [crypto_stream_chacha20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bdc39adb65838817).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8993)

  **Форма вызова [`crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8993):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_keygen(input_k)
  ```

  **Реализация C:** [stream_chacha20.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-166)

  Источник: [crypto_stream_chacha20.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-56) · [Адаптер LMX: crypto.lm2:8988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8988) · [stream_chacha20.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1c603cdfcc8b93a8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8255)

  **Форма вызова [`crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8255):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_messagebytes_max()
  ```

  **Реализация C:** [stream_chacha20.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-38)

  Источник: [crypto_stream_chacha20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-33) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2f98c8ae0ce2057c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8260)

  **Форма вызова [`crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8260):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_noncebytes()
  ```

  **Реализация C:** [stream_chacha20.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-33)

  Источник: [crypto_stream_chacha20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3e56f4f2b10b0379).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4748)

  **Форма вызова [`crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4748):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_chacha20.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-82)

  Источник: [crypto_stream_chacha20.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4637) · [stream_chacha20.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9a6dce278186bbe7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4978)

  **Форма вызова [`crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4978):**

  ```lm2
  crypto\libsodium\crypto_stream_chacha20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **Реализация C:** [stream_chacha20.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-70)

  Источник: [crypto_stream_chacha20.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_chacha20.h&lang=ru#line-49) · [Адаптер LMX: crypto.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4961) · [stream_chacha20.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fchacha20%2Fstream_chacha20.c&lang=ru#line-70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_08cd364944ae1414).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L6066)

  **Форма вызова [`crypto_stream_xchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L6066):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_xchacha20.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-29)

  Источник: [crypto_stream_xchacha20.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5993) · [stream_xchacha20.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8ebc10ecdff6a2d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8326)

  **Форма вызова [`crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8326):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_keybytes()
  ```

  **Реализация C:** [stream_xchacha20.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-11)

  Источник: [crypto_stream_xchacha20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f7b7e64153d553da).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9043)

  **Форма вызова [`crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9043):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_keygen(input_k)
  ```

  **Реализация C:** [stream_xchacha20.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-65)

  Источник: [crypto_stream_xchacha20.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-54) · [Адаптер LMX: crypto.lm2:9038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9038) · [stream_xchacha20.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ceb4864399c58710).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8331)

  **Форма вызова [`crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8331):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_messagebytes_max()
  ```

  **Реализация C:** [stream_xchacha20.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-23)

  Источник: [crypto_stream_xchacha20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-33) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_aea88c8a30be51ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8336)

  **Форма вызова [`crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8336):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_noncebytes()
  ```

  **Реализация C:** [stream_xchacha20.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-17)

  Источник: [crypto_stream_xchacha20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9b679bdc788a652f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4792)

  **Форма вызова [`crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4792):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_xchacha20.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-57)

  Источник: [crypto_stream_xchacha20.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4637) · [stream_xchacha20.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_819352fda1fcf165).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L5002)

  **Форма вызова [`crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L5002):**

  ```lm2
  crypto\libsodium\crypto_stream_xchacha20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **Реализация C:** [stream_xchacha20.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-45)

  Источник: [crypto_stream_xchacha20.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xchacha20.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4961) · [stream_xchacha20.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxchacha20%2Fstream_xchacha20.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_20679c5c83c220a6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L12001)

  Эта function шифрует или дешифрует данные с помощью ChaCha20, заданного ключа и одноразового номера.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `size` приведет к переносу счетчика битовых блоков 32.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L12001):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_crypt(input_key input_nonce input_counter input_size input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Поскольку ChaCha20 является потоковым шифром, для шифрования и дешифрования данных используется одна и та же операция.

  предупреждение: никогда не следует использовать одну и ту же пару (ключ, одноразовый номер) более одного раза. Это void даст какие-либо гарантии конфиденциальности для сообщений, зашифрованных с помощью одного и того же nonce и ключа.

  Примечание. pointer `input` и `output` должны быть либо равными, либо указывать на неперекрывающиеся buffer.

  </details>

  **Реализация C:** [chacha20.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-311)

  Источник: [chacha20.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-157) · [Адаптер LMX: crypto.lm2:11983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11983) · [chacha20.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-188) · [Адаптер LMX: crypto.lm2:11983](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11983)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_55e8cc6a33d71901).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_free`](../../docs/core_catalog/bindings/crypto.lm2#L23623)

  Эта function освобождает и очищает указанный context ChaCha20.

  **Форма вызова [`mbedtls_chacha20_free`](../../docs/core_catalog/bindings/crypto.lm2#L23623):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, он должен указывать на инициализированный context.

  </details>

  **Реализация C:** [chacha20.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-158)

  Источник: [chacha20.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-67) · [Адаптер LMX: crypto.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23617) · [chacha20.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-76) · [Адаптер LMX: crypto.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cae57c2f3490572d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_init`](../../docs/core_catalog/bindings/crypto.lm2#L23629)

  Эта function инициализирует указанный context ChaCha20.

  **Форма вызова [`mbedtls_chacha20_init`](../../docs/core_catalog/bindings/crypto.lm2#L23629):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должен быть первый API, вызываемый перед использованием context.

  Обычно за ним следуют вызовы mbedtls_chacha20_setkey() и mbedtls_chacha20_starts(), затем один или несколько вызовов `mbedtls_chacha20_update`() и, наконец, mbedtls_chacha20_free().

  </details>

  **Реализация C:** [chacha20.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-149)

  Источник: [chacha20.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-50) · [Адаптер LMX: crypto.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23617) · [chacha20.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-65) · [Адаптер LMX: crypto.lm2:23617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2344b8504c5fb14b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10298)

  Процедура проверки ChaCha20.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10298):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_self_test(input_verbose)
  ```

  **Реализация C:** [chacha20.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-526)

  Источник: [chacha20.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-196) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263) · [chacha20.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-202) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1cd551f68f7031fc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L15793)

  Эта function устанавливает ключ шифрования/дешифрования.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если ctx или ключ — NULL.

  **Форма вызова [`mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L15793):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_setkey(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  mbedtls_chacha20_starts(), чтобы установить одноразовый номер перед началом шифрования/дешифрования данных с помощью mbedtls_chacha_update().

  Примечание. После использования этой function необходимо также вызвать

  </details>

  **Реализация C:** [chacha20.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-165)

  Источник: [chacha20.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-78) · [Адаптер LMX: crypto.lm2:15783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15783) · [chacha20.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-94) · [Адаптер LMX: crypto.lm2:15783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15783)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a48325d93201f6e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/crypto.lm2#L15778)

  Эта function устанавливает nonce и начальное значение счетчика.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если ctx или nonce равен NULL.

  **Форма вызова [`mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/crypto.lm2#L15778):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_starts(input_ctx input_nonce input_counter)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. context ChaCha20 можно повторно использовать с тем же ключом, вызвав эту function для изменения nonce.

  предупреждение: вы никогда не должны использовать один и тот же nonce дважды с одним и тем же ключом.
  Это void даст какие-либо гарантии конфиденциальности для сообщений, зашифрованных с помощью одного и того же nonce и ключа.

  </details>

  **Реализация C:** [chacha20.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fchacha20.c&lang=ru#line-187)

  Источник: [chacha20.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:15766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15766) · [chacha20.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-116) · [Адаптер LMX: crypto.lm2:15766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15766)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f7ab7013c4080ff2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_chacha20_update`](../../docs/core_catalog/bindings/crypto.lm2#L15814)

  Эта function шифрует или расшифровывает данные.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CHACHA20_BAD_INPUT_DATA, если обработка byte `size` приведет к переносу счетчика битовых блоков 32.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_chacha20_update`](../../docs/core_catalog/bindings/crypto.lm2#L15814):**

  ```lm2
  crypto\mbedtls\mbedtls_chacha20_update(input_ctx input_size input_input input_output)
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

  Источник: [chacha20.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-120) · [Адаптер LMX: crypto.lm2:15798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15798) · [chacha20.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fchacha20.h&lang=ru#line-152) · [Адаптер LMX: crypto.lm2:15798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15798)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d0e4fd6b3b33bb6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: ChaCha20-Poly1305](https://ru.wikipedia.org/wiki/ChaCha20-Poly1305) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Salsa20 и XSalsa20

Потоковые операции получают байты ключевого потока или применяют их к данным через XOR.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `n`, `ic` | Ключ — 32 байта. Salsa20 nonce — 8 байтов, XSalsa20 — 24; `ic` задаёт начальный 64-битный номер 64-байтового блока. |
| `m`, `mlen`, `c`, `clen` | Xor читает `m` и пишет столько же байтов `c`; stream без xor записывает `clen` байтов ключевого потока. |
| Core: `in`, `out`, `c` | Core получает `in`[16] и необязательную константу `c`[16]; `out` имеет 64 байта для Salsa20 и 32 для HSalsa20. NULL в `c` выбирает стандартную константу. |

- [`crypto\crypto_core_hsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L4239)

  версия 20080912 DJ Bernstein Общественное достояние.

  **Форма вызова [`crypto_core_hsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L4239):**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20(input_out input_in input_k input_c)
  ```

  **Реализация C:** [core_hsalsa20_ref2.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fref2%2Fcore_hsalsa20_ref2.c&lang=ru#line-17)

  Источник: [core_hsalsa20_ref2.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fref2%2Fcore_hsalsa20_ref2.c&lang=ru#line-1) · [crypto_core_hsalsa20.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1a9a5444b7022c9a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7190)

  **Форма вызова [`crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7190):**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_constbytes()
  ```

  **Реализация C:** [core_hsalsa20.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=ru#line-19)

  Источник: [crypto_core_hsalsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_82855fe6662d504e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195)

  **Форма вызова [`crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195):**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_inputbytes()
  ```

  **Реализация C:** [core_hsalsa20.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=ru#line-9)

  Источник: [crypto_core_hsalsa20.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6e4f35127a90479e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7200)

  **Форма вызова [`crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7200):**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_keybytes()
  ```

  **Реализация C:** [core_hsalsa20.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=ru#line-14)

  Источник: [crypto_core_hsalsa20.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6192808ca2fd20fe).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7205)

  **Форма вызова [`crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7205):**

  ```lm2
  crypto\libsodium\crypto_core_hsalsa20_outputbytes()
  ```

  **Реализация C:** [core_hsalsa20.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fhsalsa20%2Fcore_hsalsa20.c&lang=ru#line-4)

  Источник: [crypto_core_hsalsa20.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_hsalsa20.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7ae86fccd823f1a0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L4247)

  **Форма вызова [`crypto_core_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L4247):**

  ```lm2
  crypto\libsodium\crypto_core_salsa20(input_out input_in input_k input_c)
  ```

  **Реализация C:** [core_salsa_ref.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-98)

  Источник: [crypto_core_salsa20.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_18a9331a30457c7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L4256)

  LCOV_EXCL_START

  **Форма вызова [`crypto_core_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L4256):**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012(input_out input_in input_k input_c)
  ```

  **Реализация C:** [core_salsa_ref.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-132)

  Источник: [core_salsa_ref.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-130) · [crypto_core_salsa2012.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9d136b21fcc90c73).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7235)

  **Форма вызова [`crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7235):**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_constbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-158)

  Источник: [crypto_core_salsa2012.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cb8cb04330182cfd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7240)

  **Форма вызова [`crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7240):**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_inputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-146)

  Источник: [crypto_core_salsa2012.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5090b3a6f7afc523).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7245)

  **Форма вызова [`crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7245):**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_keybytes()
  ```

  **Реализация C:** [core_salsa_ref.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-152)

  Источник: [crypto_core_salsa2012.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_321ccd37d9081077).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7250)

  **Форма вызова [`crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7250):**

  ```lm2
  crypto\libsodium\crypto_core_salsa2012_outputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-140)

  Источник: [crypto_core_salsa2012.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa2012.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5c1ea835dfeb86a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L4264)

  **Форма вызова [`crypto_core_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L4264):**

  ```lm2
  crypto\libsodium\crypto_core_salsa208(input_out input_in input_k input_c)
  ```

  **Реализация C:** [core_salsa_ref.c:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-164)

  Источник: [crypto_core_salsa208.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:4221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4221)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0adbd05d22354684).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7255)

  **Форма вызова [`crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7255):**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_constbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-190)

  Источник: [crypto_core_salsa208.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_857ea85f2da72f06).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7260)

  **Форма вызова [`crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7260):**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_inputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-178)

  Источник: [crypto_core_salsa208.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=ru#line-18) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_67710e5f31e5a5ab).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7265)

  **Форма вызова [`crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7265):**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_keybytes()
  ```

  **Реализация C:** [core_salsa_ref.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-184)

  Источник: [crypto_core_salsa208.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=ru#line-23) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6247f1886a2a8bc9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7270)

  **Форма вызова [`crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7270):**

  ```lm2
  crypto\libsodium\crypto_core_salsa208_outputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-172)

  Источник: [crypto_core_salsa208.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa208.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0e38b61f242bf06d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7275)

  **Форма вызова [`crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7275):**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_constbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-124)

  Источник: [crypto_core_salsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0a3c0be5972a7087).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7280)

  **Форма вызова [`crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7280):**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_inputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-112)

  Источник: [crypto_core_salsa20.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4675867fa2bc66b5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7285)

  **Форма вызова [`crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7285):**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_keybytes()
  ```

  **Реализация C:** [core_salsa_ref.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-118)

  Источник: [crypto_core_salsa20.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b9f86283934f5dd5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7290)

  **Форма вызова [`crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7290):**

  ```lm2
  crypto\libsodium\crypto_core_salsa20_outputbytes()
  ```

  **Реализация C:** [core_salsa_ref.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_core%2Fsalsa%2Fref%2Fcore_salsa_ref.c&lang=ru#line-106)

  Источник: [crypto_core_salsa20.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_core_salsa20.h&lang=ru#line-13) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fd66b557a475f73f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L6034)

  **Форма вызова [`crypto_stream_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L6034):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_salsa20.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-53)

  Источник: [crypto_stream_salsa20.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5993) · [stream_salsa20.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6c2e3e83075b992a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L6045)

  версия 20140420 DJ Bernstein Общественное достояние.

  **Форма вызова [`crypto_stream_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L6045):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_salsa2012_ref.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=ru#line-14)

  Источник: [stream_salsa2012_ref.c:1](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=ru#line-1) · [crypto_stream_salsa2012.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_72b7f4ea5564347c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8280)

  **Форма вызова [`crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8280):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_keybytes()
  ```

  **Реализация C:** [stream_salsa2012.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=ru#line-5)

  Источник: [crypto_stream_salsa2012.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-24) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e9ce3af841caef74).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9013)

  **Форма вызова [`crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9013):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_keygen(input_k)
  ```

  **Реализация C:** [stream_salsa2012.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=ru#line-23)

  Источник: [crypto_stream_salsa2012.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:9008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9008) · [stream_salsa2012.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=ru#line-22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b261ded5f138e606).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8285)

  **Форма вызова [`crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8285):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_messagebytes_max()
  ```

  **Реализация C:** [stream_salsa2012.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=ru#line-17)

  Источник: [crypto_stream_salsa2012.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8e12a0172e22f536).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8290)

  **Форма вызова [`crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8290):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_noncebytes()
  ```

  **Реализация C:** [stream_salsa2012.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fstream_salsa2012.c&lang=ru#line-11)

  Источник: [crypto_stream_salsa2012.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_eecabb60d1829637).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4759)

  **Форма вызова [`crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4759):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa2012_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_salsa2012_ref.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=ru#line-59)

  Источник: [crypto_stream_salsa2012.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa2012.h&lang=ru#line-40) · [Адаптер LMX: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4637) · [stream_salsa2012_ref.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa2012%2Fref%2Fstream_salsa2012_ref.c&lang=ru#line-59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b157686558d233bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L6056)

  LCOV_EXCL_START

  **Форма вызова [`crypto_stream_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L6056):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_salsa208_ref.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=ru#line-16)

  Источник: [stream_salsa208_ref.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=ru#line-13) · [crypto_stream_salsa208.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7906d9610e000348).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8296)

  LCOV_EXCL_START

  **Форма вызова [`crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8296):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_keybytes()
  ```

  <a id="worked-capi_47edd2f31d67d4c3"></a>
  **Пример на LMX · `crypto_stream_salsa208_keybytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_stream_salsa208_keybytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto\libsodium\crypto_stream_salsa208_keybytes()
      hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [stream_salsa208.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-7)

  Источник: [stream_salsa208.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-4) · [crypto_stream_salsa208.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-24) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_47edd2f31d67d4c3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9023)

  **Форма вызова [`crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9023):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_keygen(input_k)
  ```

  **Реализация C:** [stream_salsa208.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-25)

  Источник: [crypto_stream_salsa208.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-49) · [Адаптер LMX: crypto.lm2:9018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9018) · [stream_salsa208.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4df8cba490295d0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8301)

  **Форма вызова [`crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8301):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_messagebytes_max()
  ```

  **Реализация C:** [stream_salsa208.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-19)

  Источник: [crypto_stream_salsa208.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a155bdcc4d6a7146).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8306)

  **Форма вызова [`crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8306):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_noncebytes()
  ```

  **Реализация C:** [stream_salsa208.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fstream_salsa208.c&lang=ru#line-13)

  Источник: [crypto_stream_salsa208.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_92d2beb187843869).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4770)

  **Форма вызова [`crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4770):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa208_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_salsa208_ref.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=ru#line-61)

  Источник: [crypto_stream_salsa208.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa208.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4637) · [stream_salsa208_ref.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa208%2Fref%2Fstream_salsa208_ref.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_99a03131d0fc3b0d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8311)

  **Форма вызова [`crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8311):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_keybytes()
  ```

  **Реализация C:** [stream_salsa20.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-35)

  Источник: [crypto_stream_salsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_61814b008aef9b96).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9033)

  **Форма вызова [`crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9033):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_keygen(input_k)
  ```

  **Реализация C:** [stream_salsa20.c:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-77)

  Источник: [crypto_stream_salsa20.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-54) · [Адаптер LMX: crypto.lm2:9028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9028) · [stream_salsa20.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fb35c69ad7695ce3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8316)

  **Форма вызова [`crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8316):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_messagebytes_max()
  ```

  **Реализация C:** [stream_salsa20.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-47)

  Источник: [crypto_stream_salsa20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-33) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_98d478dfe647e7f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8321)

  **Форма вызова [`crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8321):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_noncebytes()
  ```

  **Реализация C:** [stream_salsa20.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-41)

  Источник: [crypto_stream_salsa20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4bc12eb32e1860a7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4781)

  **Форма вызова [`crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4781):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_salsa20.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-69)

  Источник: [crypto_stream_salsa20.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4637) · [stream_salsa20.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a258c60c035ea761).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4990)

  **Форма вызова [`crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L4990):**

  ```lm2
  crypto\libsodium\crypto_stream_salsa20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **Реализация C:** [stream_salsa20.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-60)

  Источник: [crypto_stream_salsa20.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_salsa20.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4961) · [stream_salsa20.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fsalsa20%2Fstream_salsa20.c&lang=ru#line-60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_aaf1bc3caad986ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L6076)

  **Форма вызова [`crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L6076):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [stream_xsalsa20.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-8)

  Источник: [crypto_stream_xsalsa20.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5993) · [stream_xsalsa20.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-8)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f66d96d5d562ffe9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8341)

  **Форма вызова [`crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8341):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_keybytes()
  ```

  **Реализация C:** [stream_xsalsa20.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-45)

  Источник: [crypto_stream_xsalsa20.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e7e30a3b856fe0ed).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9053)

  **Форма вызова [`crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L9053):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_keygen(input_k)
  ```

  **Реализация C:** [stream_xsalsa20.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-63)

  Источник: [crypto_stream_xsalsa20.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-54) · [Адаптер LMX: crypto.lm2:9048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-9048) · [stream_xsalsa20.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_847fef1b6787e704).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8346)

  **Форма вызова [`crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8346):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_messagebytes_max()
  ```

  **Реализация C:** [stream_xsalsa20.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-57)

  Источник: [crypto_stream_xsalsa20.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-33) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e2c8a55e1e4e2557).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8351)

  **Форма вызова [`crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8351):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_noncebytes()
  ```

  **Реализация C:** [stream_xsalsa20.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-51)

  Источник: [crypto_stream_xsalsa20.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d9a5557eb144c791).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4812)

  **Форма вызова [`crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4812):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [stream_xsalsa20.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-37)

  Источник: [crypto_stream_xsalsa20.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4637) · [stream_xsalsa20.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4a347cd530edef59).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L5014)

  **Форма вызова [`crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L5014):**

  ```lm2
  crypto\libsodium\crypto_stream_xsalsa20_xor_ic(input_c input_m input_mlen input_n input_ic input_k)
  ```

  **Реализация C:** [stream_xsalsa20.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-22)

  Источник: [crypto_stream_xsalsa20.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream_xsalsa20.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:4961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4961) · [stream_xsalsa20.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fxsalsa20%2Fstream_xsalsa20.c&lang=ru#line-22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0dbc69dc8e510604).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Шифрование IP-адресов

Семейство преобразует адреса выбранным ключом; варианты различаются форматом входа и дополнительными параметрами.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `out` | `in` содержит исходное двоичное представление IP-адреса или шифротекст; `out` получает преобразованное представление. Направление выбирается encrypt/decrypt. |
| `k`, `t` | `k` — ключ выбранного варианта IPcrypt; ND/NDX encrypt дополнительно получает tweak `t`. Размеры key/input/output/tweak берутся у соответствующих size-функций. |

- [`crypto\crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7420)

  **Форма вызова [`crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7420):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_bytes()
  ```

  <a id="worked-capi_b591a47b11475341"></a>
  **Пример на LMX · `crypto_ipcrypt_bytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_ipcrypt_bytes()` байтов?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_ipcrypt_bytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [crypto_ipcrypt.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-24)

  Источник: [crypto_ipcrypt.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-17) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b591a47b11475341).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6221)

  **Форма вызова [`crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6221):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_decrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-128)

  Источник: [crypto_ipcrypt.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-85) · [Адаптер LMX: crypto.lm2:6213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6213)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_180b17e032fbbb4d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6229)

  **Форма вызова [`crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6229):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_encrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-120)

  Источник: [crypto_ipcrypt.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-79) · [Адаптер LMX: crypto.lm2:6213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6213)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7725907f9c1986f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7425)

  **Форма вызова [`crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7425):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_keybytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-30)

  Источник: [crypto_ipcrypt.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b3397bcf2995b478).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8858)

  **Форма вызова [`crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8858):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_keygen(input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-96)

  Источник: [crypto_ipcrypt.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-64) · [Адаптер LMX: crypto.lm2:8854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8854)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9dbeffaef6d6af8e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6273)

  **Форма вызова [`crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6273):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_decrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-145)

  Источник: [crypto_ipcrypt.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-98) · [Адаптер LMX: crypto.lm2:6264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_908093c40f7c9ee1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6289)

  **Форма вызова [`crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6289):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_encrypt(input_out input_in input_t input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-136)

  Источник: [crypto_ipcrypt.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-91) · [Адаптер LMX: crypto.lm2:6278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6278)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_79ae2369ce33cd86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7430)

  **Форма вызова [`crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7430):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_inputbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-48)

  Источник: [crypto_ipcrypt.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-33) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7b6cf59d14627927).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7435)

  **Форма вызова [`crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7435):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_keybytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-36)

  Источник: [crypto_ipcrypt.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_48090b2117914d19).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8876)

  **Форма вызова [`crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8876):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_keygen(input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-102)

  Источник: [crypto_ipcrypt.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-67) · [Адаптер LMX: crypto.lm2:8872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8872)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f8cbc26f3cf5851d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7440)

  **Форма вызова [`crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7440):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_outputbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-54)

  Источник: [crypto_ipcrypt.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-37) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d306f5ff7a064a4c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7445)

  **Форма вызова [`crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7445):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_nd_tweakbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-42)

  Источник: [crypto_ipcrypt.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1056380849142d95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6243)

  **Форма вызова [`crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6243):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_decrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-162)

  Источник: [crypto_ipcrypt.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-111) · [Адаптер LMX: crypto.lm2:6234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5c078d34cbb36e4b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6259)

  **Форма вызова [`crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6259):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_encrypt(input_out input_in input_t input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-153)

  Источник: [crypto_ipcrypt.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-104) · [Адаптер LMX: crypto.lm2:6248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5848ac0a9e01802c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7450)

  **Форма вызова [`crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7450):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_inputbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-72)

  Источник: [crypto_ipcrypt.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-49) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_531e3c5e9099bd8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7455)

  **Форма вызова [`crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7455):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_keybytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-60)

  Источник: [crypto_ipcrypt.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a306db5f91d4c64b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8867)

  **Форма вызова [`crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8867):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_keygen(input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-108)

  Источник: [crypto_ipcrypt.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-71) · [Адаптер LMX: crypto.lm2:8863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8863)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7816aec9fbf3eee4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7460)

  **Форма вызова [`crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7460):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_outputbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-78)

  Источник: [crypto_ipcrypt.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-53) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a77f84785069214a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7465)

  **Форма вызова [`crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7465):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_ndx_tweakbytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-66)

  Источник: [crypto_ipcrypt.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-45) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_eff7ca2132b0c1fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7470)

  **Форма вызова [`crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7470):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_bytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-90)

  Источник: [crypto_ipcrypt.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-61) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ffb179dc66f4a731).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6303)

  **Форма вызова [`crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6303):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_decrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-178)

  Источник: [crypto_ipcrypt.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-123) · [Адаптер LMX: crypto.lm2:6294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2858feb66334b31d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6312)

  **Форма вызова [`crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L6312):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_encrypt(input_out input_in input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-170)

  Источник: [crypto_ipcrypt.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-117) · [Адаптер LMX: crypto.lm2:6294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_836944de67556f55).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7475)

  **Форма вызова [`crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7475):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_keybytes()
  ```

  **Реализация C:** [crypto_ipcrypt.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-84)

  Источник: [crypto_ipcrypt.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-57) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b78a2e4bbc6334bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8885)

  **Форма вызова [`crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8885):**

  ```lm2
  crypto\libsodium\crypto_ipcrypt_pfx_keygen(input_k)
  ```

  **Реализация C:** [crypto_ipcrypt.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_ipcrypt%2Fcrypto_ipcrypt.c&lang=ru#line-114)

  Источник: [crypto_ipcrypt.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_ipcrypt.h&lang=ru#line-75) · [Адаптер LMX: crypto.lm2:8881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e8b665ff16308ba6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Генерация ключевого потока

Функции получают поток байтов или объединяют его с сообщением через XOR.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `n` | Ключ и nonce выбранного libsodium stream primitive; размеры возвращают keybytes и noncebytes. |
| `c`, `clen`, `m`, `mlen` | `crypto_stream` записывает `clen` байтов ключевого потока в `c`; `crypto_stream_xor` читает `m` и записывает `mlen` преобразованных байтов в `c`. |

- [`crypto\crypto_stream`](../../docs/core_catalog/bindings/crypto.lm2#L6003)

  **Форма вызова [`crypto_stream`](../../docs/core_catalog/bindings/crypto.lm2#L6003):**

  ```lm2
  crypto\libsodium\crypto_stream(input_c input_clen input_n input_k)
  ```

  **Реализация C:** [crypto_stream.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-30)

  Источник: [crypto_stream.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:5993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5993) · [crypto_stream.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e96bfbf04d6e3d84).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8265)

  **Форма вызова [`crypto_stream_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L8265):**

  ```lm2
  crypto\libsodium\crypto_stream_keybytes()
  ```

  <a id="worked-capi_f293857cdcc5cce1"></a>
  **Пример на LMX · `crypto_stream_keybytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_stream_keybytes()` байтов?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_stream_keybytes(), hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [crypto_stream.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-6)

  Источник: [crypto_stream.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-26) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f293857cdcc5cce1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8983)

  **Форма вызова [`crypto_stream_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8983):**

  ```lm2
  crypto\libsodium\crypto_stream_keygen(input_k)
  ```

  **Реализация C:** [crypto_stream.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-46)

  Источник: [crypto_stream.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-52) · [Адаптер LMX: crypto.lm2:8978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8978) · [crypto_stream.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_56570987913717a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8270)

  **Форма вызова [`crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L8270):**

  ```lm2
  crypto\libsodium\crypto_stream_messagebytes_max()
  ```

  **Реализация C:** [crypto_stream.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-18)

  Источник: [crypto_stream.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d05b46461c71c201).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8275)

  **Форма вызова [`crypto_stream_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L8275):**

  ```lm2
  crypto\libsodium\crypto_stream_noncebytes()
  ```

  **Реализация C:** [crypto_stream.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-12)

  Источник: [crypto_stream.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-30) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_03fe4c3df302fa53).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6748)

  **Форма вызова [`crypto_stream_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6748):**

  ```lm2
  crypto\libsodium\crypto_stream_primitive()
  ```

  **Реализация C:** [crypto_stream.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-24)

  Источник: [crypto_stream.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_758f32917bb28931).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_stream_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4801)

  **Форма вызова [`crypto_stream_xor`](../../docs/core_catalog/bindings/crypto.lm2#L4801):**

  ```lm2
  crypto\libsodium\crypto_stream_xor(input_c input_m input_mlen input_n input_k)
  ```

  **Реализация C:** [crypto_stream.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-38)

  Источник: [crypto_stream.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_stream.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-4637) · [crypto_stream.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_stream%2Fcrypto_stream.c&lang=ru#line-38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a6d2bf04cf9b6cf2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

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

- [`crypto\mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15056)

  Эта function выполняет операцию AES-CBC шифрования или дешифрования полных блоков.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_INPUT_LENGTH в случае сбоя.

  **Форма вызова [`mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15056):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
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

  Источник: [aes.c:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1069) · [aes.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-253) · [Адаптер LMX: crypto.lm2:15035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15035)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_82f7693205ec1a29).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15030)

  Эта function выполняет операцию шифрования или дешифрования AES-CFB128 .

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15030):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_cfb128(input_ctx input_mode input_length input_iv_off input_iv input_input input_output)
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

  Источник: [aes.c:1289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1289) · [aes.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-349) · [Адаптер LMX: crypto.lm2:15008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15008)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2cea451c30b00df4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/crypto.lm2#L15071)

  Эта function выполняет операцию шифрования или дешифрования AES-CFB8 .

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/crypto.lm2#L15071):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_cfb8(input_ctx input_mode input_length input_iv input_input input_output)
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

  Источник: [aes.c:1351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1351) · [aes.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-397) · [Адаптер LMX: crypto.lm2:15035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15035)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e769ee4d89ffbb02).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15099)

  Эта function выполняет операцию шифрования или дешифрования AES-CTR .

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15099):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_ctr(input_ctx input_length input_nc_off input_nonce_counter input_stream_block input_input input_output)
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

  Источник: [aes.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1434) · [aes.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-499) · [Адаптер LMX: crypto.lm2:15076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15076)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_461e675f1a073c66).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15003)

  Эта function выполняет операцию одноблочного шифрования или дешифрования AES.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15003):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_ecb(input_ctx input_mode input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он выполняет операцию, определенную в parameter `mode` (шифрование или дешифрование), в buffer входных данных, определенном в parameter `input`.

  mbedtls_aes_init(), и mbedtls_aes_setkey_enc() или mbedtls_aes_setkey_dec() должны быть вызваны перед первым вызовом этого API с тем же context.

  AES-ECB блочное шифрование/дешифрование

  </details>

  **Реализация C:** [aes.c:1024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1024)

  Источник: [aes.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1021) · [aes.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-223) · [Адаптер LMX: crypto.lm2:14987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cafd740030aaebb8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/crypto.lm2#L15124)

  Эта function выполняет операцию шифрования или дешифрования (AES-OFB (Output Feedback Mode).

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/crypto.lm2#L15124):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_ofb(input_ctx input_length input_iv_off input_iv input_input input_output)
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

  Источник: [aes.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1395) · [aes.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-443) · [Адаптер LMX: crypto.lm2:15104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_271050a513a0e30f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/crypto.lm2#L15182)

  Эта function выполняет операцию шифрования или дешифрования AES-XTS  для всего блока данных XTS.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_INPUT_LENGTH, если размер `length` меньше блока AES (16 byte) или если длина \p больше блоков 2^20 (16 MiB).

  **Форма вызова [`mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/crypto.lm2#L15182):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_crypt_xts(input_ctx input_mode input_length input_data_unit input_input input_output)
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

  Источник: [aes.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1180) · [aes.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-304) · [Адаптер LMX: crypto.lm2:15158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cc5f330f87ccbc3b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_free`](../../docs/core_catalog/bindings/crypto.lm2#L23504)

  Эта function освобождает и очищает указанный context AES.

  **Форма вызова [`mbedtls_aes_free`](../../docs/core_catalog/bindings/crypto.lm2#L23504):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_free(input_ctx)
  ```

  **Реализация C:** [aes.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-497)

  Источник: [aes.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-109) · [Адаптер LMX: crypto.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23498) · [aes.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-116) · [Адаптер LMX: crypto.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23498)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bea167a923487409).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_init`](../../docs/core_catalog/bindings/crypto.lm2#L23510)

  Эта function инициализирует указанный context AES.

  **Форма вызова [`mbedtls_aes_init`](../../docs/core_catalog/bindings/crypto.lm2#L23510):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должен быть первый API, вызываемый перед использованием context.

  </details>

  **Реализация C:** [aes.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-492)

  Источник: [aes.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-99) · [Адаптер LMX: crypto.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23498) · [aes.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-107) · [Адаптер LMX: crypto.lm2:23498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23498)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bd78d54a4f68c9a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10463)

  Процедура проверки.

  **Результат:** `0` об успехе.
  `1` при сбое.

  **Форма вызова [`mbedtls_aes_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10463):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_self_test(input_verbose)
  ```

  <a id="worked-capi_6355911b98313bfc"></a>
  **Пример на LMX · `mbedtls_aes_self_test`**

  Проверим `AES` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_aes_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  </details>

  **Реализация C:** [aes.c:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1817)

  Источник: [aes.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-1814) · [aes.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-616) · [Адаптер LMX: crypto.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6355911b98313bfc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L14972)

  Эта function устанавливает ключ дешифрования.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH в случае сбоя.

  **Форма вызова [`mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L14972):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_setkey_dec(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расписание ключей AES (расшифровка)

  </details>

  **Реализация C:** [aes.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-687)

  Источник: [aes.c:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-683) · [aes.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-159) · [Адаптер LMX: crypto.lm2:14960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14960)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_16c43cf0c1d82088).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L14982)

  Эта function устанавливает cryptographic key.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH в случае сбоя.

  **Форма вызова [`mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L14982):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_setkey_enc(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Расписание ключей AES (шифрование)

  </details>

  **Реализация C:** [aes.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-576)

  Источник: [aes.c:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-572) · [aes.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-139) · [Адаптер LMX: crypto.lm2:14960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14960)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_98dcfbc9bcd87a88).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/crypto.lm2#L23521)

  Эта function освобождает и очищает указанный context AES XTS .

  **Форма вызова [`mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/crypto.lm2#L23521):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_free(input_ctx)
  ```

  **Реализация C:** [aes.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-513)

  Источник: [aes.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-129) · [Адаптер LMX: crypto.lm2:23515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23515) · [aes.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-136) · [Адаптер LMX: crypto.lm2:23515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23515)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4f991aaaa405d50f).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/crypto.lm2#L23527)

  Эта function инициализирует указанный context AES XTS .

  **Форма вызова [`mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/crypto.lm2#L23527):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должен быть первый API, вызываемый перед использованием context.

  </details>

  **Реализация C:** [aes.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-507)

  Источник: [aes.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-119) · [Адаптер LMX: crypto.lm2:23515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23515) · [aes.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-127) · [Адаптер LMX: crypto.lm2:23515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23515)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_93bd3240f9f178a5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15142)

  Эта function подготавливает context XTS для расшифровки и устанавливает ключ расшифровки.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH в случае сбоя.

  **Форма вызова [`mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15142):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_setkey_dec(input_ctx input_key input_keybits)
  ```

  **Реализация C:** [aes.c:806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-806)

  Источник: [aes.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-201) · [Адаптер LMX: crypto.lm2:15129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15129) · [aes.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-218) · [Адаптер LMX: crypto.lm2:15129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91b5a9f93a16c56f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15153)

  Эта function подготавливает context XTS для шифрования и устанавливает cryptographic key.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_AES_INVALID_KEY_LENGTH в случае сбоя.

  **Форма вызова [`mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15153):**

  ```lm2
  crypto\mbedtls\mbedtls_aes_xts_setkey_enc(input_ctx input_key input_keybits)
  ```

  **Реализация C:** [aes.c:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-782)

  Источник: [aes.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-180) · [Адаптер LMX: crypto.lm2:15129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15129) · [aes.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-197) · [Адаптер LMX: crypto.lm2:15129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_63b4be51f715be50).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14945)

  Внутренняя function расшифровки блока AES. Это доступно только для того, чтобы можно было переопределить его, используя MBEDTLS_AES_DECRYPT_ALT.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14945):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_aes_decrypt(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  AES-ECB расшифровка блока

  </details>

  **Реализация C:** [aes.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-945)

  Источник: [aes.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-941) · [aes.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-598) · [Адаптер LMX: crypto.lm2:14933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14933)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_439eb0c478ea8d86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14955)

  Внутренняя function блочного шифрования AES. Это доступно только для возможности переопределить его с помощью MBEDTLS_AES_ENCRYPT_ALT.

  **Результат:** `0` об успехе.

  **Форма вызова [`mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L14955):**

  ```lm2
  crypto\mbedtls\mbedtls_internal_aes_encrypt(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  AES-ECB блочное шифрование

  </details>

  **Реализация C:** [aes.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-883)

  Источник: [aes.c:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faes.c&lang=ru#line-879) · [aes.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faes.h&lang=ru#line-581) · [Адаптер LMX: crypto.lm2:14933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14933)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2230c161b42b3d79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\runtime_has_aesni`](../../docs/core_catalog/bindings/crypto.lm2#L6600)

  **Форма вызова [`sodium_runtime_has_aesni`](../../docs/core_catalog/bindings/crypto.lm2#L6600):**

  ```lm2
  crypto\libsodium\runtime_has_aesni()
  ```

  **Реализация C:** [runtime.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fruntime.c&lang=ru#line-391)

  Источник: [runtime.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fruntime.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:6595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d3989f537c8a1c9a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: AES (стандарт шифрования)](https://ru.wikipedia.org/wiki/AES_%28%D1%81%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82_%D1%88%D0%B8%D1%84%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F%29) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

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

- [`crypto\mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15282)

  Эта function выполняет операцию ARIA-CBC шифрования или дешифрования полных блоков.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15282):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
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

  Источник: [aria.c:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-509) · [aria.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-147) · [Адаптер LMX: crypto.lm2:15260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6b01b7bf9726a40e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15255)

  Эта function выполняет операцию шифрования или дешифрования ARIA-CFB128 .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15255):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_cfb128(input_ctx input_mode input_length input_iv_off input_iv input_input input_output)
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

  Источник: [aria.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-560) · [aria.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-197) · [Адаптер LMX: crypto.lm2:15231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15231)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9e5688e2f9083a9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15311)

  Эта function выполняет операцию шифрования или дешифрования ARIA-CTR .

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15311):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_ctr(input_ctx input_length input_nc_off input_nonce_counter input_stream_block input_input input_output)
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

  Источник: [aria.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-617) · [aria.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-248) · [Адаптер LMX: crypto.lm2:15287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15287)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3eb4d3122a8ba7ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15226)

  Эта function выполняет операцию одноблочного шифрования или дешифрования ARIA.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15226):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_crypt_ecb(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Он выполняет шифрование или дешифрование (в зависимости от того, был ли установлен ключ для шифрования при дешифровании) в buffer входных данных, определенном в parameter `input`.

  mbedtls_aria_init(), и mbedtls_aria_setkey_enc() или mbedtls_aria_setkey_dec() должны быть вызваны перед первым вызовом этого API с тем же context.

  Зашифровать блок

  </details>

  **Реализация C:** [aria.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-441)

  Источник: [aria.c:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-438) · [aria.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-122) · [Адаптер LMX: crypto.lm2:15214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15214)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b712ef48deda7271).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_free`](../../docs/core_catalog/bindings/crypto.lm2#L23538)

  Эта function освобождает и очищает указанный context ARIA.

  **Форма вызова [`mbedtls_aria_free`](../../docs/core_catalog/bindings/crypto.lm2#L23538):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Очистить context

  </details>

  **Реализация C:** [aria.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-499)

  Источник: [aria.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-498) · [aria.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-73) · [Адаптер LMX: crypto.lm2:23532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bbd42e6898ed0924).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_init`](../../docs/core_catalog/bindings/crypto.lm2#L23544)

  Эта function инициализирует указанный context ARIA.

  **Форма вызова [`mbedtls_aria_init`](../../docs/core_catalog/bindings/crypto.lm2#L23544):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это должен быть первый API, вызываемый перед использованием context.

  Инициализировать context

  </details>

  **Реализация C:** [aria.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-493)

  Источник: [aria.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-492) · [aria.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-63) · [Адаптер LMX: crypto.lm2:23532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8c0ec49dcc516ce2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10270)

  Процедура проверки.

  **Результат:** `0` в случае успеха или `1` в случае неудачи.

  **Форма вызова [`mbedtls_aria_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10270):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_self_test(input_verbose)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  План осмотра

  </details>

  **Реализация C:** [aria.c:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-811)

  Источник: [aria.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-808) · [aria.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-331) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_427c6c5c832e5d24).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15199)

  Эта function устанавливает ключ дешифрования.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15199):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_setkey_dec(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить ключ дешифрования

  </details>

  **Реализация C:** [aria.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-409)

  Источник: [aria.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-405) · [aria.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-102) · [Адаптер LMX: crypto.lm2:15187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f8ee665a1475546d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15209)

  Эта function устанавливает cryptographic key.

  **Результат:** `0` об успехе.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15209):**

  ```lm2
  crypto\mbedtls\mbedtls_aria_setkey_enc(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Установить cryptographic key

  </details>

  **Реализация C:** [aria.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-347)

  Источник: [aria.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Faria.c&lang=ru#line-344) · [aria.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Faria.h&lang=ru#line-82) · [Адаптер LMX: crypto.lm2:15187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15187)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_af1c36bc1c3748bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L22966)

  Эта function возвращает ненулевое значение, если размер IV для данного шифра является переменным.

  **Результат:** Ненулевое значение, если размер IV является переменным, и `0` в противном случае.
  `0`, если данный pointer равен `NULL.`.

  **Форма вызова [`mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L22966):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_has_variable_iv_size(input_info)
  ```

  <a id="worked-capi_e628d2c2d29ecf36"></a>
  **Пример на LMX · `mbedtls_cipher_info_has_variable_iv_size`**

  Сверим ответ `mbedtls_cipher_info_has_variable_iv_size` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := crypto\mbedtls\mbedtls_cipher_info_has_variable_iv_size(info)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [cipher.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-583) · [Адаптер LMX: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22959)

  Источник: [cipher.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-574) · [Адаптер LMX: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22959) · [cipher.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-583) · [Адаптер LMX: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22959)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e628d2c2d29ecf36).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22973)

  Эта function возвращает ненулевое значение, если длина ключа для данного шифра является переменной.

  **Результат:** Ненулевое значение, если длина ключа переменная, в противном случае `0`.
  `0`, если данный pointer равен `NULL.`.

  **Форма вызова [`mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22973):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_has_variable_key_bitlen(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-564) · [Адаптер LMX: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22959)

  Источник: [cipher.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-555) · [Адаптер LMX: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22959) · [cipher.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-564) · [Адаптер LMX: crypto.lm2:22959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22959)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c23322176225eb9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Camellia

После задания ключа выбранный режим обрабатывает блоки сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key`, `keybits` | Контекст Camellia подготавливается ключом: `keybits` = 128, 192 или 256 бит.  |
| `mode`, `input`, `output`, `length` | `mode` выбирает encrypt/decrypt. ECB читает и записывает 16 байт; CBC получает `length`, кратную 16. Потоковые режимы задают длину в байтах. |
| `iv`, `iv_off` | `iv` содержит 16 байт; режимы с `iv_off` сохраняют позицию 0…15 и обновлённый `iv` между частями сообщения. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR использует два 16-байтовых рабочих буфера и offset 0…15. Первый вызов начинает с `nc_off` = 0; продолжение сохраняет все три значения. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15491)

  Выполните операцию шифрования/дешифрования buffer CAMELLIA-CBC .

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L15491):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Camellia-CBC буферное шифрование/дешифрование

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  С другой стороны, если вам необходимо сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  </details>

  **Реализация C:** [camellia.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-519)

  Источник: [camellia.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-516) · [camellia.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-123) · [Адаптер LMX: crypto.lm2:15471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c299aef477e9f6dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15466)

  Выполните операцию шифрования/дешифрования buffer CAMELLIA-CFB128 .

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L15466):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_cfb128(input_ctx input_mode input_length input_iv_off input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Camellia-CFB128 буферное шифрование/дешифрование

  Примечание. Из-за особенностей режима CFB вам следует использовать один и тот же ключ как для шифрования, так и для дешифрования. В частности, вызовам этой function должно предшествовать расписание ключей через mbedtls_camellia_setkey_enc() независимо от того, является ли `mode` #MBEDTLS_CAMELLIA_ENCRYPT или #MBEDTLS_CAMELLIA_DECRYPT.

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  С другой стороны, если вам необходимо сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  </details>

  **Реализация C:** [camellia.c:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-569)

  Источник: [camellia.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-566) · [camellia.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-160) · [Адаптер LMX: crypto.lm2:15443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2c9cd82bd5d275f2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15517)

  Выполните операцию шифрования/дешифрования buffer CAMELLIA-CTR .

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L15517):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_ctr(input_ctx input_length input_nc_off input_nonce_counter input_stream_block input_input input_output)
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

  Источник: [camellia.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-619) · [camellia.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-207) · [Адаптер LMX: crypto.lm2:15496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15496)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8ae42bb16e1d543e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15438)

  Выполните операцию шифрования/дешифрования блока CAMELLIA-ECB .

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L15438):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_crypt_ecb(input_ctx input_mode input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Camellia-ECB блочное шифрование/дешифрование

  </details>

  **Реализация C:** [camellia.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-453)

  Источник: [camellia.c:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-450) · [camellia.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-102) · [Адаптер LMX: crypto.lm2:15425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15425)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bd9a7eed8a22efbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_free`](../../docs/core_catalog/bindings/crypto.lm2#L23588)

  Очистите context CAMELLIA.

  **Форма вызова [`mbedtls_camellia_free`](../../docs/core_catalog/bindings/crypto.lm2#L23588):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, его необходимо инициализировать.

  </details>

  **Реализация C:** [camellia.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-279)

  Источник: [camellia.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-59) · [Адаптер LMX: crypto.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23582) · [camellia.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0de4d686df882fe1).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_init`](../../docs/core_catalog/bindings/crypto.lm2#L23594)

  Инициализируйте context CAMELLIA.

  **Форма вызова [`mbedtls_camellia_init`](../../docs/core_catalog/bindings/crypto.lm2#L23594):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_init(input_ctx)
  ```

  **Реализация C:** [camellia.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-274)

  Источник: [camellia.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-51) · [Адаптер LMX: crypto.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23582) · [camellia.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-57) · [Адаптер LMX: crypto.lm2:23582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_19cbd650ea8e6be6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10284)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10284):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_self_test(input_verbose)
  ```

  <a id="worked-capi_e27e9e53b0f35970"></a>
  **Пример на LMX · `mbedtls_camellia_self_test`**

  Проверим `CAMELLIA` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_camellia_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  **Реализация C:** [camellia.c:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-862)

  Источник: [camellia.c:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-859) · [camellia.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-292) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e27e9e53b0f35970).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15411)

  Выполните операцию расписания ключей CAMELLIA для расшифровки.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L15411):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_setkey_dec(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  192 или `256.`

  Расписание ключей Камелии (расшифровка)

  </details>

  **Реализация C:** [camellia.c:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-403)

  Источник: [camellia.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-399) · [camellia.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-85) · [Адаптер LMX: crypto.lm2:15400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1d45527e9f0e1351).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15420)

  Выполните операцию расписания ключей CAMELLIA для шифрования.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L15420):**

  ```lm2
  crypto\mbedtls\mbedtls_camellia_setkey_enc(input_ctx input_key input_keybits)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  192 или `256.`

  Расписание ключей Camellia (шифрование)

  </details>

  **Реализация C:** [camellia.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-291)

  Источник: [camellia.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcamellia.c&lang=ru#line-288) · [camellia.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcamellia.h&lang=ru#line-68) · [Адаптер LMX: crypto.lm2:15400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d26ca577c96e85bb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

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

- [`crypto\mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16074)

  Эта function проверяет тег на наличие шифров AEAD. В настоящее время поддерживается GCM и ChaCha20+Poly1305. Его необходимо вызывать после mbedtls_cipher_finish() или mbedtls_cipher_finish_padded().

  **Результат:** `0` об успехе.
  Конкретный error code при сбое.

  **Форма вызова [`mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16074):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_check_tag(input_ctx input_tag input_tag_len)
  ```

  **Реализация C:** [cipher.c:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1254)

  Источник: [cipher.h:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1082) · [Адаптер LMX: crypto.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16061) · [cipher.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1096) · [Адаптер LMX: crypto.lm2:16061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c26a460c8e5182f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L16177)

  Общая универсальная function шифрования/дешифрования для всех шифров, кроме конструкций AEAD.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED при расшифровке ожидает полного блока, но не получает его.
  #MBEDTLS_ERR_CIPHER_INVALID_PADDING при неправильном заполнении при расшифровке.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L16177):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_crypt(input_ctx input_iv input_iv_len input_input input_ilen input_output input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL.

  Пакетно-ориентированная оболочка для режимов, отличных от AEAD.

  Примечание. Некоторые шифры не используют IV и nonce. Для этих шифров используйте `iv` = NULL  и `iv_len` = 0..

  </details>

  **Реализация C:** [cipher.c:1335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1335)

  Источник: [cipher.c:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1332) · [cipher.h:1100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1100) · [Адаптер LMX: crypto.lm2:16150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16150)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d68df717b8acc142).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16293)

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

  **Форма вызова [`mbedtls_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L16293):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_finish(input_ctx input_output input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: эта function сообщает о недопустимом заполнении посредством error code. Злоумышленники смогут расшифровать зашифрованные данные, если они смогут отправить выбранные зашифрованные тексты и определить, имеет ли он допустимое заполнение или нет, либо посредством прямого наблюдения, либо через побочный канал, такой как синхронизация. Это известно как атака оракула заполнения.
  Поэтому приложения, вызывающие эту function для расшифровки с использованием шифра, включающего заполнение, должны позаботиться об обработке ошибок. Предпочтительно, чтобы такие приложения использовали mbedtls_cipher_finish_padded() вместо этой function.

  </details>

  **Реализация C:** [cipher.c:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1134)

  Источник: [cipher.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-970) · [Адаптер LMX: crypto.lm2:16275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16275) · [cipher.h:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1011) · [Адаптер LMX: crypto.lm2:16275](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16275)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_12f978ee0e7dce9c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/crypto.lm2#L16317)

  Общая function завершения шифрования. Если данные все еще необходимо удалить из неполного блока, содержащиеся в нем данные дополняются до размера последнего блока и записываются в buffer `output`.

  **Результат:** `0` об успехе.
  Также `0` для расшифровки с неверным заполнением.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_FULL_BLOCK_EXPECTED при расшифровке ожидает полного блока, но не получает его.
  error code, зависящий от шифрования, в случае сбоя.

  **Форма вызова [`mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/crypto.lm2#L16317):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_finish_padded(input_ctx input_output input_olen input_invalid_padding)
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

  Источник: [cipher.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1014) · [Адаптер LMX: crypto.lm2:16298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16298) · [cipher.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1057) · [Адаптер LMX: crypto.lm2:16298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ad00e3a4a288801b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_free`](../../docs/core_catalog/bindings/crypto.lm2#L23676)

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

  **Форма вызова [`mbedtls_cipher_free`](../../docs/core_catalog/bindings/crypto.lm2#L23676):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_free(input_ctx)
  ```

  **Реализация C:** [cipher.c:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-207)

  Источник: [cipher.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-600) · [Адаптер LMX: crypto.lm2:23669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23669) · [cipher.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-609) · [Адаптер LMX: crypto.lm2:23669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5f4f7a6546379d0d).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L22942)

  Эта function возвращает размер блока данного шифра в byte.

  **Результат:** Размер блока базового шифра.
  `1`, если шифр является потоковым.
  `0`, если `ctx` не был инициализирован.

  **Форма вызова [`mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L22942):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_block_size(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-685) · [Адаптер LMX: crypto.lm2:22934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22934)

  Источник: [cipher.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-675) · [Адаптер LMX: crypto.lm2:22934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22934) · [cipher.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-685) · [Адаптер LMX: crypto.lm2:22934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22934)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_778debfdc02875d6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/crypto.lm2#L22907)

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

  **Форма вызова [`mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/crypto.lm2#L22907):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_cipher_mode(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-704) · [Адаптер LMX: crypto.lm2:22900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22900)

  Источник: [cipher.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-695) · [Адаптер LMX: crypto.lm2:22900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22900) · [cipher.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-704) · [Адаптер LMX: crypto.lm2:22900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22900)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_49bcac531bfceebd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L22889)

  Эта function возвращает размер IV или nonce шифра в byte.

  **Результат:** Рекомендуемый размер IV, если IV не установлен.
  `0` для шифров, не использующих IV или nonce.
  Фактический размер, если установлен IV.

  **Форма вызова [`mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L22889):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_iv_size(input_ctx)
  ```

  <a id="worked-capi_3aa2417f793de706"></a>
  **Пример на LMX · `mbedtls_cipher_get_iv_size`**

  Сверим ответ `mbedtls_cipher_get_iv_size` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := crypto\mbedtls\mbedtls_cipher_get_iv_size(ctx)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [cipher.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-724) · [Адаптер LMX: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22881)

  Источник: [cipher.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-714) · [Адаптер LMX: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22881) · [cipher.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-724) · [Адаптер LMX: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3aa2417f793de706).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22896)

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

  **Форма вызова [`mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22896):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_key_bitlen(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-785) · [Адаптер LMX: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22881)

  Источник: [cipher.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-776) · [Адаптер LMX: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22881) · [cipher.h:785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-785) · [Адаптер LMX: crypto.lm2:22881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cdc0d9d0fb3c8982).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22877)

  Эта function возвращает имя данного шифра в виде string.

  **Результат:** Название шифра.
  NULL, если `ctx` не был инициализирован.

  **Форма вызова [`mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22877):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_name(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-766) · [Адаптер LMX: crypto.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22870)

  Источник: [cipher.h:757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-757) · [Адаптер LMX: crypto.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22870) · [cipher.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-766) · [Адаптер LMX: crypto.lm2:22870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22870)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4426f7d2807b17c2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/crypto.lm2#L22930)

  Эта function возвращает работу данного шифра.

  **Результат:** type операции: #MBEDTLS_ENCRYPT или #MBEDTLS_DECRYPT.
  #MBEDTLS_OPERATION_NONE, если `ctx` не был инициализирован.

  **Форма вызова [`mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/crypto.lm2#L22930):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_operation(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-804) · [Адаптер LMX: crypto.lm2:22922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22922)

  Источник: [cipher.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-796) · [Адаптер LMX: crypto.lm2:22922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22922) · [cipher.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-804) · [Адаптер LMX: crypto.lm2:22922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22922)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e6a007ed0a52479).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22918)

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

  **Форма вызова [`mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22918):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_get_type(input_ctx)
  ```

  **Реализация в заголовке:** [cipher.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-747) · [Адаптер LMX: crypto.lm2:22911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22911)

  Источник: [cipher.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-739) · [Адаптер LMX: crypto.lm2:22911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22911) · [cipher.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-747) · [Адаптер LMX: crypto.lm2:22911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22911)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8b179796b1a2fc1d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L10136)

  Эта function извлекает structure информации о шифре, связанную с данным именем шифра.

  **Результат:** structure информации о шифре, связанная с данным `cipher_name.`
  `NULL` , если соответствующая информация о шифре не найдена.

  **Форма вызова [`mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L10136):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_from_string(input_cipher_name)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL.

  </details>

  **Реализация C:** [cipher.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-100)

  Источник: [cipher.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-392) · [Адаптер LMX: crypto.lm2:10128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10128) · [cipher.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-403) · [Адаптер LMX: crypto.lm2:10128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_82bd8495eadeb6ba).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10185)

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

  **Форма вызова [`mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L10185):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_from_type(input_cipher_type)
  ```

  **Реализация C:** [cipher.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-86)

  Источник: [cipher.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-405) · [Адаптер LMX: crypto.lm2:10177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10177) · [cipher.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-415) · [Адаптер LMX: crypto.lm2:10177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dcf590484b53af57).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/crypto.lm2#L11978)

  Эта function извлекает structure информации о шифре, связанную с данным шифром ID, размером ключа и режимом.

  **Результат:** structure информации о шифре, связанная с данным `cipher_id.`
  `NULL` , если соответствующая информация о шифре не найдена.

  **Форма вызова [`mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/crypto.lm2#L11978):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_from_values(input_cipher_id input_key_bitlen input_mode)
  ```

  **Реализация C:** [cipher.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-118)

  Источник: [cipher.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-417) · [Адаптер LMX: crypto.lm2:11965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11965) · [cipher.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-431) · [Адаптер LMX: crypto.lm2:11965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-11965)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_988219325a09d819).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L23006)

  Эта function возвращает размер блока данной информационной structure шифра в byte.

  **Результат:** Размер блока шифра.
  `1`, если шифр является потоковым.
  `0`, если `info` равен `NULL.`

  **Форма вызова [`mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L23006):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_block_size(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-545) · [Адаптер LMX: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22999)

  Источник: [cipher.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-535) · [Адаптер LMX: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22999) · [cipher.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-545) · [Адаптер LMX: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22999)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f1357dd5b052c4a1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L23013)

  Эта function возвращает размер IV или nonce для информационной structure шифрования в byte.

  **Результат:** Рекомендуемый размер IV.
  `0` для шифров, не использующих IV или nonce.
  `0`, если `info` равен `NULL.`

  **Форма вызова [`mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L23013):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_iv_size(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-525) · [Адаптер LMX: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22999)

  Источник: [cipher.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-515) · [Адаптер LMX: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22999) · [cipher.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-525) · [Адаптер LMX: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22999)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e7dab7c64b802dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23021)

  Получите размер ключа для информационной structure шифрования.

  **Результат:** Длина ключа в bit.
  Для шифров переменного размера это длина по умолчанию.
  Для DES сюда входят bit четности.
  `0`, если `info` равен `NULL.`

  **Форма вызова [`mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L23021):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_key_bitlen(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-484) · [Адаптер LMX: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22999)

  Источник: [cipher.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-473) · [Адаптер LMX: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22999) · [cipher.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-484) · [Адаптер LMX: crypto.lm2:22999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22999)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_016a51ae39592fb4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/crypto.lm2#L22984)

  Получите режим работы для информационной structure шифрования.

  **Результат:** Режим шифрования (`MBEDTLS_MODE_xxx`).
  #MBEDTLS_MODE_NONE, если `info` — `NULL.`

  **Форма вызова [`mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/crypto.lm2#L22984):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_mode(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-463) · [Адаптер LMX: crypto.lm2:22977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22977)

  Источник: [cipher.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-454) · [Адаптер LMX: crypto.lm2:22977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22977) · [cipher.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-463) · [Адаптер LMX: crypto.lm2:22977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22977)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6379cbfd616f30cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22955)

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

  **Форма вызова [`mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L22955):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_name(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-505) · [Адаптер LMX: crypto.lm2:22947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22947)

  Источник: [cipher.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-494) · [Адаптер LMX: crypto.lm2:22947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22947) · [cipher.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-505) · [Адаптер LMX: crypto.lm2:22947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22947)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2baa5c43db5e7dc3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22995)

  Получите идентификатор информационной structure шифра.

  **Результат:** Полный идентификатор шифра (`MBEDTLS_CIPHER_xxx`).
  #MBEDTLS_CIPHER_NONE, если `info` — `NULL.`

  **Форма вызова [`mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L22995):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_info_get_type(input_info)
  ```

  **Реализация в заголовке:** [cipher.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-444) · [Адаптер LMX: crypto.lm2:22988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22988)

  Источник: [cipher.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-435) · [Адаптер LMX: crypto.lm2:22988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22988) · [cipher.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-444) · [Адаптер LMX: crypto.lm2:22988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22988)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_00ce75ae59fe2d2e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_init`](../../docs/core_catalog/bindings/crypto.lm2#L23682)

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

  **Форма вызова [`mbedtls_cipher_init`](../../docs/core_catalog/bindings/crypto.lm2#L23682):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_init(input_ctx)
  ```

  **Реализация C:** [cipher.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-202)

  Источник: [cipher.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-593) · [Адаптер LMX: crypto.lm2:23669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23669) · [cipher.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-598) · [Адаптер LMX: crypto.lm2:23669](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5405aee85c4e6ff5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_list`](../../docs/core_catalog/bindings/crypto.lm2#L22162)

  Эта function получает список шифров, поддерживаемых модулем общего шифрования.

  **Результат:** Статически выделенный array идентификаторов шифрования type cipher_type_t. Последняя запись равна нулю.

  **Форма вызова [`mbedtls_cipher_list`](../../docs/core_catalog/bindings/crypto.lm2#L22162):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_list()
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Для любого идентификатора шифрования в возвращаемом списке вы можете получить соответствующую общую structure информации о шифре с помощью mbedtls_cipher_info_from_type(), которую затем можно использовать для подготовки context шифрования с помощью mbedtls_cipher_setup().

  </details>

  **Реализация C:** [cipher.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-65)

  Источник: [cipher.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-377) · [Адаптер LMX: crypto.lm2:22155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22155) · [cipher.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-390) · [Адаптер LMX: crypto.lm2:22155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22155)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d1ae7bfb2d41dbd7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_reset`](../../docs/core_catalog/bindings/crypto.lm2#L23665)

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

  **Форма вызова [`mbedtls_cipher_reset`](../../docs/core_catalog/bindings/crypto.lm2#L23665):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_reset(input_ctx)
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

  Источник: [cipher.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-883) · [Адаптер LMX: crypto.lm2:23651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23651) · [cipher.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-916) · [Адаптер LMX: crypto.lm2:23651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d501e3ac9f4d9ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L16039)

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

  **Форма вызова [`mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L16039):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_set_iv(input_ctx input_iv input_iv_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Некоторые шифры не используют IV и nonce. Для этих шифров эта function не имеет никакого эффекта.

  Примечание. Для #MBEDTLS_CIPHER_CHACHA20 длина nonce должна быть 12, а начальное значение счетчика — 0.

  Примечание. Для #MBEDTLS_CIPHER_CHACHA20_POLY1305 длина nonce должна быть 12.

  </details>

  **Реализация C:** [cipher.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-413)

  Источник: [cipher.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-855) · [Адаптер LMX: crypto.lm2:16025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16025) · [cipher.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-879) · [Адаптер LMX: crypto.lm2:16025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_58779f49ed6ac044).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L16221)

  Эта function устанавливает режим заполнения для режимов шифрования, использующих дополнение.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE, если выбранный режим заполнения не поддерживается.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA, если режим шифрования не поддерживает заполнение.

  **Форма вызова [`mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L16221):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_set_padding_mode(input_ctx input_mode)
  ```

  **Реализация C:** [cipher.c:1148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1148)

  Источник: [cipher.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-836) · [Адаптер LMX: crypto.lm2:16210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16210) · [cipher.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-851) · [Адаптер LMX: crypto.lm2:16210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_0644fe4935f7f8e2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L15989)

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

  **Форма вызова [`mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L15989):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_setkey(input_ctx input_key input_key_bitlen input_operation)
  ```

  **Реализация C:** [cipher.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-303)

  Источник: [cipher.h:814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-814) · [Адаптер LMX: crypto.lm2:15973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15973) · [cipher.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-830) · [Адаптер LMX: crypto.lm2:15973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15973)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c8ce7dbff99b5d37).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_setup`](../../docs/core_catalog/bindings/crypto.lm2#L16237)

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

  **Форма вызова [`mbedtls_cipher_setup`](../../docs/core_catalog/bindings/crypto.lm2#L16237):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_setup(input_ctx input_cipher_info)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. После вызова этой function вы должны вызвать mbedtls_cipher_setkey() и, если в режиме используется дополнение, mbedtls_cipher_set_padding_mode(), то для каждого сообщения, которое необходимо зашифровать или расшифровать с помощью этого ключа, либо:
  - mbedtls_cipher_crypt() для одноразовой обработки в режимах, отличных от AEAD;
  - mbedtls_cipher_auth_encrypt_ext() или mbedtls_cipher_auth_decrypt_ext() для однократной обработки с режимами AEAD или NIST_KW;
  - для обработки нескольких частей см. документацию mbedtls_cipher_reset().

  </details>

  **Реализация C:** [cipher.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-246)

  Источник: [cipher.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-612) · [Адаптер LMX: crypto.lm2:16226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16226) · [cipher.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-638) · [Адаптер LMX: crypto.lm2:16226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16226)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5afa9db0ac1f81d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/crypto.lm2#L16256)

  Эта function инициализирует context шифрования для использования на основе PSA с заданным примитивом шифрования.

  **Результат:** `0` об успехе.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA при сбое проверки parameter.
  #MBEDTLS_ERR_CIPHER_ALLOC_FAILED, если выделение context, специфичного для шифрования, не удалось.

  **Форма вызова [`mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/crypto.lm2#L16256):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_setup_psa(input_ctx input_cipher_info input_taglen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарела: эта function устарела и будет удалена в будущей версии библиотеки.
  Вместо этого используйте psa_aead_xxx() / psa_cipher_xxx()  напрямую.

  примечание: информацию о PSA см. в #MBEDTLS_USE_PSA_CRYPTO.

  </details>

  **Реализация C:** [cipher.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-268)

  Источник: [cipher.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-643) · [Адаптер LMX: crypto.lm2:16242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16242) · [cipher.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-669) · [Адаптер LMX: crypto.lm2:16242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_68cf3c1d31798689).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L16205)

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

  **Форма вызова [`mbedtls_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L16205):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_update(input_ctx input_input input_ilen input_output input_olen)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL.

  </details>

  **Реализация C:** [cipher.c:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-580)

  Источник: [cipher.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-935) · [Адаптер LMX: crypto.lm2:16182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16182) · [cipher.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-965) · [Адаптер LMX: crypto.lm2:16182](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16182)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_083dd5f2ce287d85).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16006)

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

  **Форма вызова [`mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L16006):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_update_ad(input_ctx input_ad input_ad_len)
  ```

  **Реализация C:** [cipher.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-532)

  Источник: [cipher.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-919) · [Адаптер LMX: crypto.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15994) · [cipher.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-931) · [Адаптер LMX: crypto.lm2:15994](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15994)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d7b6f697badda5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16336)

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

  **Форма вызова [`mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L16336):**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_write_tag(input_ctx input_tag input_tag_len)
  ```

  **Реализация C:** [cipher.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fcipher.c&lang=ru#line-1208)

  Источник: [cipher.h:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1062) · [Адаптер LMX: crypto.lm2:16322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16322) · [cipher.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fcipher.h&lang=ru#line-1079) · [Адаптер LMX: crypto.lm2:16322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16322)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cb9f563a19685326).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_can_do_cipher`](../../docs/core_catalog/bindings/crypto.lm2#L13242)

  Сообщите, готов ли PSA к этому шифру.

  **Результат:** 1, если PSA может обрабатывать `cipher_alg`, 0 , в противном случае.

  **Форма вызова [`psa_can_do_cipher`](../../docs/core_catalog/bindings/crypto.lm2#L13242):**

  ```lm2
  crypto\mbedtls\psa_can_do_cipher(input_key_type input_cipher_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: При использовании встроенной версии ядра PSA (т.е.
  #MBEDTLS_PSA_CRYPTO_C установлен), на данный момент эта function проверяет только состояние подсистемы драйвера, а не type ключа и алгоритм.
  Это может быть улучшено в будущем.

  </details>

  **Реализация C:** [psa_crypto.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-293)

  Источник: [crypto_extra.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-782) · [Адаптер LMX: crypto.lm2:13233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13233) · [crypto_extra.h:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-795) · [Адаптер LMX: crypto.lm2:13233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4e76845ff367ff0c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24373)

  Прервать операцию шифрования.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_cipher_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24373):**

  ```lm2
  crypto\mbedtls\psa_cipher_abort(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прерывание операции освобождает все связанные ресурсы, за исключением самой structure операции. После прерывания object операции можно повторно использовать для другой операции, снова вызвав psa_cipher_encrypt_setup() или psa_cipher_decrypt_setup().

  Вы можете вызвать эту function в любое время после инициализации object операции, как описано в #psa_cipher_operation_t.

  В частности, вызов psa_cipher_abort() после завершения операции вызовом psa_cipher_abort() или psa_cipher_finish() безопасен и не имеет никакого эффекта.

  </details>

  **Реализация C:** [psa_crypto.c:4712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4712)

  Источник: [crypto.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2027) · [Адаптер LMX: crypto.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24363) · [crypto.h:2052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2052) · [Адаптер LMX: crypto.lm2:24363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9d8d43102a6a6bd0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12842)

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

  **Форма вызова [`psa_cipher_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12842):**

  ```lm2
  crypto\mbedtls\psa_cipher_decrypt(input_key input_alg input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function расшифровывает сообщение, зашифрованное симметричным шифром.

  ключ несовместим с `alg.`. Alg не поддерживается или не является алгоритмом шифрования.

  </details>

  **Реализация C:** [psa_crypto.c:4807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4807)

  Источник: [crypto.h:1641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1641) · [Адаптер LMX: crypto.lm2:12814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12814) · [crypto.h:1680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1680) · [Адаптер LMX: crypto.lm2:12814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12814)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6d17218fc232a490).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20427)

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

  **Форма вызова [`psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20427):**

  ```lm2
  crypto\mbedtls\psa_cipher_decrypt_setup(input_operation input_key input_alg)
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

  Источник: [crypto.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1791) · [Адаптер LMX: crypto.lm2:20407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20407) · [crypto.h:1850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1850) · [Адаптер LMX: crypto.lm2:20407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_325aff741c88a7be).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12864)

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

  **Форма вызова [`psa_cipher_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L12864):**

  ```lm2
  crypto\mbedtls\psa_cipher_encrypt(input_key input_alg input_input input_input_length input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function шифрует сообщение случайным IV (вектором инициализации). Используйте интерфейс многочастной операции с
  object #psa_cipher_operation_t для предоставления других форм IV.

  ключ несовместим с `alg.`. Alg не поддерживается или не является алгоритмом шифрования.

  </details>

  **Реализация C:** [psa_crypto.c:4730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4730)

  Источник: [crypto.h:1594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1594) · [Адаптер LMX: crypto.lm2:12814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12814) · [crypto.h:1633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1633) · [Адаптер LMX: crypto.lm2:12814](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12814)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6f2991f788df8c86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20445)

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

  **Форма вызова [`psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20445):**

  ```lm2
  crypto\mbedtls\psa_cipher_encrypt_setup(input_operation input_key input_alg)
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

  Источник: [crypto.h:1728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1728) · [Адаптер LMX: crypto.lm2:20407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20407) · [crypto.h:1787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1787) · [Адаптер LMX: crypto.lm2:20407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8ed99954391c9975).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20494)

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

  **Форма вызова [`psa_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20494):**

  ```lm2
  crypto\mbedtls\psa_cipher_finish(input_operation input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Приложение должно вызвать psa_cipher_encrypt_setup() или psa_cipher_decrypt_setup() перед вызовом этой function. Выбор function настройки определяет, будет ли эта function шифровать или расшифровывать входные данные.

  Эта function завершает шифрование или дешифрование сообщения, сформированного путем объединения входных данных, переданных предыдущим вызовам psa_cipher_update().

  Когда эта function завершается успешно, операция становится неактивной.
  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_cipher_abort().

  </details>

  **Реализация C:** [psa_crypto.c:4659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4659)

  Источник: [crypto.h:1977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1977) · [Адаптер LMX: crypto.lm2:20472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20472) · [crypto.h:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-2022) · [Адаптер LMX: crypto.lm2:20472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20472)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a0aa5a005dd92a45).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_generate_iv`](../../docs/core_catalog/bindings/crypto.lm2#L20468)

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

  **Форма вызова [`psa_cipher_generate_iv`](../../docs/core_catalog/bindings/crypto.lm2#L20468):**

  ```lm2
  crypto\mbedtls\psa_cipher_generate_iv(input_operation input_iv input_iv_size input_iv_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function генерирует случайный IV (вектор инициализации), одноразовый номер или начальное значение счетчика для операции шифрования в зависимости от выбранного алгоритма, type ключа и размера ключа.

  Приложение должно вызвать psa_cipher_encrypt_setup() перед вызовом этой function.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_cipher_abort().

  </details>

  **Реализация C:** [psa_crypto.c:4518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4518)

  Источник: [crypto.h:1854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1854) · [Адаптер LMX: crypto.lm2:20450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20450) · [crypto.h:1888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1888) · [Адаптер LMX: crypto.lm2:20450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20450)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_98aeb11187970db1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22216)

  Возвращает начальное значение для object операции шифрования.

  **Форма вызова [`psa_cipher_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22216):**

  ```lm2
  crypto\mbedtls\psa_cipher_operation_init()
  ```

  **Реализация в заголовке:** [crypto_struct.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-121) · [Адаптер LMX: crypto.lm2:22210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22210)

  Источник: [crypto.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1724) · [Адаптер LMX: crypto.lm2:22210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22210) · [crypto.h:1726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1726) · [Адаптер LMX: crypto.lm2:22210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c7a36fee4801cd2d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L20375)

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

  **Форма вызова [`psa_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L20375):**

  ```lm2
  crypto\mbedtls\psa_cipher_set_iv(input_operation input_iv input_iv_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function устанавливает IV (вектор инициализации), nonce или начальное значение счетчика для операции шифрования или дешифрования.

  Приложение должно вызвать psa_cipher_encrypt_setup() перед вызовом этой function.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_cipher_abort().

  Примечание. При шифровании приложения должны использовать psa_cipher_generate_iv() вместо этой function, если только не реализован протокол, требующий неслучайного IV.

  </details>

  **Реализация C:** [psa_crypto.c:4575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-4575)

  Источник: [crypto.h:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1893) · [Адаптер LMX: crypto.lm2:20358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20358) · [crypto.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1929) · [Адаптер LMX: crypto.lm2:20358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_045e22e0f0cba5bf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L20402)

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

  **Форма вызова [`psa_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L20402):**

  ```lm2
  crypto\mbedtls\psa_cipher_update(input_operation input_input input_input_length input_output input_output_size input_output_length)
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

  Источник: [crypto.h:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1933) · [Адаптер LMX: crypto.lm2:20380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20380) · [crypto.h:1970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-1970) · [Адаптер LMX: crypto.lm2:20380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20380)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_89610bd35ae5e94f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\crypto_block_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L456)

  Очистите context шифрования/дешифрования.

  **Результат:** Возвращает APR_ENOTIMPL, если не поддерживается.

  **Форма вызова [`apr_crypto_block_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L456):**

  ```lm2
  crypto\apr_util\crypto_block_cleanup(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. После очистки context можно использовать повторно, если это необходимо.

  </details>

  **Реализация C:** [apr_crypto.c:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-635)

  Источник: [apr_crypto.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-475) · [Адаптер LMX: crypto.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-449) · [apr_crypto.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-481) · [Адаптер LMX: crypto.lm2:449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-449)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_dc907dbef6cca061).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L404)

  Расшифруйте данные, предоставленные входом, и запишите их на выход.

  **Результат:** APR_ECRYPT, если произошла ошибка. Возвращает APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L404):**

  ```lm2
  crypto\apr_util\crypto_block_decrypt(input_out input_outlen input_in input_inlen input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: количество записанных byte будет записано в outlen. Если out равен NULL, outlen будет содержать максимальный размер buffer, необходимый для хранения данных, включая любые данные, сгенерированные apr_crypto_block_decrypt_finish ниже. Если *out указывает на NULL, из предоставленного пула будет создан buffer достаточно большого размера. Если *out указывает на значение, отличное от NULL, вместо этого это значение будет использоваться в качестве buffer.

  </details>

  **Реализация C:** [apr_crypto.c:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-598)

  Источник: [apr_crypto.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-432) · [Адаптер LMX: crypto.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-389) · [apr_crypto.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-450) · [Адаптер LMX: crypto.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-389)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_569a026a2aa8cecc).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L433)

  Расшифруйте окончательный блок данных, запишите его.

  **Результат:** APR_ECRYPT, если произошла ошибка.
  APR_EPADDING, если заполнение было включено и блок был неправильно отформатирован.
  APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L433):**

  ```lm2
  crypto\apr_util\crypto_block_decrypt_finish(input_out input_outlen input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При необходимости последний блок будет записан после заполнения. Обычно последний блок записывается в тот же buffer, который используется apr_crypto_block_decrypt, со offset на количество byte, возвращенных в том виде, в каком они были фактически записаны вызовом apr_crypto_block_decrypt(). После этого вызова context очищается и может быть повторно использован apr_crypto_block_decrypt_init().

  </details>

  **Реализация C:** [apr_crypto.c:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-623)

  Источник: [apr_crypto.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-454) · [Адаптер LMX: crypto.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-420) · [apr_crypto.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-472) · [Адаптер LMX: crypto.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_468ea2c610d6aff7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_decrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L237)

  Инициализируйте context для расшифровки произвольных данных с использованием заданного ключа.

  **Результат:** Возвращает APR_ENOIV, если вектор инициализации требуется, но не указан.
  Возвращает APR_EINIT, если серверной части не удалось инициализировать context. Возвращает APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_decrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L237):**

  ```lm2
  crypto\apr_util\crypto_block_decrypt_init(input_ctx input_blockSize input_iv input_key input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если *ctx — NULL, из пула будет создан apr_crypto_block_t. Если
  *ctx — это не NULL, *ctx должен указывать на ранее созданную structure.

  </details>

  **Реализация C:** [apr_crypto.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-573)

  Источник: [apr_crypto.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-415) · [Адаптер LMX: crypto.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-221) · [apr_crypto.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-428) · [Адаптер LMX: crypto.lm2:221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-221)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_35829cc15b231c92).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L415)

  Зашифруйте данные, предоставленные на входе, и запишите их на выход.

  **Результат:** APR_ECRYPT, если произошла ошибка. Возвращает APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L415):**

  ```lm2
  crypto\apr_util\crypto_block_encrypt(input_out input_outlen input_in input_inlen input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  примечание: количество записанных byte будет записано в outlen. Если out равен NULL, outlen будет содержать максимальный размер buffer, необходимый для хранения данных, включая любые данные, сгенерированные apr_crypto_block_encrypt_finish ниже. Если *out указывает на NULL, из предоставленного пула будет создан buffer достаточно большого размера. Если *out указывает на значение, отличное от NULL, вместо этого это значение будет использоваться в качестве buffer.

  </details>

  **Реализация C:** [apr_crypto.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-529)

  Источник: [apr_crypto.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-372) · [Адаптер LMX: crypto.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-389) · [apr_crypto.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-390) · [Адаптер LMX: crypto.lm2:389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-389)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_241950f06d7beae7).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L444)

  Зашифровать окончательный блок данных и записать его.

  **Результат:** APR_ECRYPT, если произошла ошибка.
  APR_EPADDING, если заполнение было включено и блок был неправильно отформатирован.
  APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L444):**

  ```lm2
  crypto\apr_util\crypto_block_encrypt_finish(input_out input_outlen input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При необходимости последний блок будет записан после заполнения. Обычно последний блок записывается в тот же buffer, который используется apr_crypto_block_encrypt, со offset на количество byte, возвращенных в том виде, в каком они были фактически записаны вызовом apr_crypto_block_encrypt(). После этого вызова context очищается и может быть повторно использован apr_crypto_block_encrypt_init().

  </details>

  **Реализация C:** [apr_crypto.c:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-554)

  Источник: [apr_crypto.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-394) · [Адаптер LMX: crypto.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-420) · [apr_crypto.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-412) · [Адаптер LMX: crypto.lm2:420](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-420)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_57b358449166ca40).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_block_encrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L216)

  Инициализируйте context для шифрования произвольных данных с использованием заданного ключа.

  **Результат:** Возвращает APR_ENOIV, если вектор инициализации требуется, но не указан.
  Возвращает APR_EINIT, если серверной части не удалось инициализировать context. Возвращает APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_block_encrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L216):**

  ```lm2
  crypto\apr_util\crypto_block_encrypt_init(input_ctx input_iv input_key input_blockSize input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если *ctx — NULL, из пула будет создан apr_crypto_block_t. Если
  *ctx — это не NULL, *ctx должен указывать на ранее созданную structure.

  </details>

  **Реализация C:** [apr_crypto.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-504)

  Источник: [apr_crypto.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-352) · [Адаптер LMX: crypto.lm2:198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-198) · [apr_crypto.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-368) · [Адаптер LMX: crypto.lm2:198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-198)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_3786d98a675ecaa6).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### DES и Triple DES

Семейство содержит подготовку ключей, проверку их свойств и обработку блоков.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key` | DES использует ключ из 8 байт; 2-`key` Triple DES — `key`[16], 3-`key` — `key`[24]. Setkey подготавливает context к encrypt/decrypt. |
| `input`, `output`, `mode`, `length`, `iv` | ECB обрабатывает 8 байтов; CBC получает `length`, кратную 8, и изменяемый `iv`[8]. `mode` выбирает направление. |
| `SK`, `verbose` | Низкоуровневый setkey записывает schedule в `SK`; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L16555)

  3DES-CBC буферное шифрование/дешифрование

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_DES_INVALID_INPUT_LENGTH.

  **Форма вызова [`mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L16555):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  С другой стороны, если вам необходимо сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-724)

  Источник: [des.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-321) · [Адаптер LMX: crypto.lm2:16538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16538) · [des.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-346) · [Адаптер LMX: crypto.lm2:16538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dd23677cfb29aefc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L16489)

  3DES-ECB блочное шифрование/дешифрование

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L16489):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_crypt_ecb(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-682)

  Источник: [des.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-302) · [Адаптер LMX: crypto.lm2:16478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16478) · [des.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-316) · [Адаптер LMX: crypto.lm2:16478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e7059e8ef9a328bd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_free`](../../docs/core_catalog/bindings/crypto.lm2#L23709)

  Очистить context Triple-DES

  **Форма вызова [`mbedtls_des3_free`](../../docs/core_catalog/bindings/crypto.lm2#L23709):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-284)

  Источник: [des.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-102) · [Адаптер LMX: crypto.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23704) · [des.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-111) · [Адаптер LMX: crypto.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7dc90e8e7708e275).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_init`](../../docs/core_catalog/bindings/crypto.lm2#L23715)

  Инициализировать context Triple-DES

  **Форма вызова [`mbedtls_des3_init`](../../docs/core_catalog/bindings/crypto.lm2#L23715):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-279)

  Источник: [des.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-91) · [Адаптер LMX: crypto.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23704) · [des.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-100) · [Адаптер LMX: crypto.lm2:23704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a2bce947d6edf41e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16503)

  Расписание ключей Triple-DES (bit 112, расшифровка)

  **Результат:** 0

  **Форма вызова [`mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16503):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set2key_dec(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-529)

  Источник: [des.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-204) · [Адаптер LMX: crypto.lm2:16494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16494) · [des.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-217) · [Адаптер LMX: crypto.lm2:16494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16494)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_907770f0981a5656).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16511)

  Расписание ключей Triple-DES (bit 112, шифрование)

  **Результат:** 0

  **Форма вызова [`mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16511):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set2key_enc(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-515)

  Источник: [des.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-188) · [Адаптер LMX: crypto.lm2:16494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16494) · [des.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-201) · [Адаптер LMX: crypto.lm2:16494](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16494)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_34586ce921fb7f56).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16525)

  Расписание ключей Triple-DES (bit 168, расшифровка)

  **Результат:** 0

  **Форма вызова [`mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16525):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set3key_dec(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-579)

  Источник: [des.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-236) · [Адаптер LMX: crypto.lm2:16516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16516) · [des.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-249) · [Адаптер LMX: crypto.lm2:16516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16516)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_02c1e63c8fdb90f5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16533)

  Расписание ключей Triple-DES (bit 168, шифрование)

  **Результат:** 0

  **Форма вызова [`mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16533):**

  ```lm2
  crypto\mbedtls\mbedtls_des3_set3key_enc(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-565)

  Источник: [des.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-220) · [Адаптер LMX: crypto.lm2:16516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16516) · [des.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-233) · [Адаптер LMX: crypto.lm2:16516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16516)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_229cbe434f3ec066).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L16614)

  DES-CBC буферное шифрование/дешифрование

  **Форма вызова [`mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L16614):**

  ```lm2
  crypto\mbedtls\mbedtls_des_crypt_cbc(input_ctx input_mode input_length input_iv input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. При выходе содержимое IV обновляется, так что вы можете снова вызвать ту же function для следующего блока(ов) данных и получить тот же результат, как если бы она была зашифрована за один вызов. Это позволяет использовать "streaming".
  С другой стороны, если вам необходимо сохранить содержимое IV, вам следует либо сохранить его вручную, либо вместо этого использовать модуль шифрования.

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-626)

  Источник: [des.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-271) · [Адаптер LMX: crypto.lm2:16598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16598) · [des.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-294) · [Адаптер LMX: crypto.lm2:16598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16598)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_009465f4070500e7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L16571)

  DES-ECB блочное шифрование/дешифрование

  **Результат:** 0 в случае успеха

  **Форма вызова [`mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L16571):**

  ```lm2
  crypto\mbedtls\mbedtls_des_crypt_ecb(input_ctx input_input input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-594)

  Источник: [des.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-252) · [Адаптер LMX: crypto.lm2:16560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16560) · [des.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-266) · [Адаптер LMX: crypto.lm2:16560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16560)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3d81a5e1347a6a7f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_free`](../../docs/core_catalog/bindings/crypto.lm2#L23725)

  Очистить context DES

  **Форма вызова [`mbedtls_des_free`](../../docs/core_catalog/bindings/crypto.lm2#L23725):**

  ```lm2
  crypto\mbedtls\mbedtls_des_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-270)

  Источник: [des.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-80) · [Адаптер LMX: crypto.lm2:23720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23720) · [des.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-89) · [Адаптер LMX: crypto.lm2:23720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23720)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_f4b3eb52fe7bb706).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_init`](../../docs/core_catalog/bindings/crypto.lm2#L23731)

  Инициализировать context DES

  **Форма вызова [`mbedtls_des_init`](../../docs/core_catalog/bindings/crypto.lm2#L23731):**

  ```lm2
  crypto\mbedtls\mbedtls_des_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-265)

  Источник: [des.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-69) · [Адаптер LMX: crypto.lm2:23720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23720) · [des.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-78) · [Адаптер LMX: crypto.lm2:23720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23720)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e29412e78e09478).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/crypto.lm2#L10222)

  Убедитесь, что четность ключа для данного ключа нечетна.

  **Результат:** 0 — четность в порядке, 1 — если четность неправильная.

  **Форма вызова [`mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/crypto.lm2#L10222):**

  ```lm2
  crypto\mbedtls\mbedtls_des_key_check_key_parity(input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключи DES имеют длину 56, но каждый byte дополняется bit четности для обеспечения проверки.

  Проверяет четность данного ключа, возвращает 1 в случае ошибки, 0 в случае SUCCESS.

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-324)

  Источник: [des.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-321) · [des.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-127) · [Адаптер LMX: crypto.lm2:10215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6dab15e1dc48b479).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/crypto.lm2#L10229)

  Убедитесь, что ключ не является слабым или полуслабым ключом DES.

  **Результат:** 0, если слабый ключ не найден, 1, если слабый ключ идентифицирован.

  **Форма вызова [`mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/crypto.lm2#L10229):**

  ```lm2
  crypto\mbedtls\mbedtls_des_key_check_weak(input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-381)

  Источник: [des.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-144) · [Адаптер LMX: crypto.lm2:10215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10215) · [des.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-156) · [Адаптер LMX: crypto.lm2:10215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bb7e243644fc8284).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/crypto.lm2#L24671)

  Установите четность ключа для данного ключа на нечетную.

  **Форма вызова [`mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/crypto.lm2#L24671):**

  ```lm2
  crypto\mbedtls\mbedtls_des_key_set_parity(input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Ключи DES имеют длину 56, но каждый byte дополняется bit четности, чтобы обеспечить проверку.

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-312)

  Источник: [des.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-113) · [Адаптер LMX: crypto.lm2:24666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24666) · [des.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-125) · [Адаптер LMX: crypto.lm2:24666](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24666)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8645e35c3965a0e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10470)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_des_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10470):**

  ```lm2
  crypto\mbedtls\mbedtls_des_self_test(input_verbose)
  ```

  <a id="worked-capi_7e7511bfd0c09f6e"></a>
  **Пример на LMX · `mbedtls_des_self_test`**

  Проверим `DES` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_des_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  **Реализация C:** [des.c:834](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-834)

  Источник: [des.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-831) · [des.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-371) · [Адаптер LMX: crypto.lm2:10456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_7e7511bfd0c09f6e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L22138)

  Внутренняя function key expansion. Доступ к ней открыт только для возможности переопределения; см. MBEDTLS_DES_SETKEY_ALT.

  **Форма вызова [`mbedtls_des_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L22138):**

  ```lm2
  crypto\mbedtls\mbedtls_des_setkey(input_SK input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-395)

  Источник: [des.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-354) · [Адаптер LMX: crypto.lm2:22131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22131) · [des.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-366) · [Адаптер LMX: crypto.lm2:22131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ac827f391b4c7af5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16585)

  Расписание ключей DES (bit 56, расшифровка)

  **Результат:** 0

  **Форма вызова [`mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L16585):**

  ```lm2
  crypto\mbedtls\mbedtls_des_setkey_dec(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-474)

  Источник: [des.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-173) · [Адаптер LMX: crypto.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16576) · [des.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-186) · [Адаптер LMX: crypto.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16576)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_89987a4d8ec29086).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16593)

  Расписание ключей DES (bit 56, шифрование)

  **Результат:** 0

  **Форма вызова [`mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L16593):**

  ```lm2
  crypto\mbedtls\mbedtls_des_setkey_enc(input_ctx input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: DES/3DES считаются слабыми шифрами, и их использование представляет собой угрозу безопасности. Вместо этого мы рекомендуем рассмотреть более сильные шифры.

  </details>

  **Реализация C:** [des.c:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fdes.c&lang=ru#line-464)

  Источник: [des.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-158) · [Адаптер LMX: crypto.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16576) · [des.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fdes.h&lang=ru#line-171) · [Адаптер LMX: crypto.lm2:16576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-16576)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a09e28d08e980d39).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`oid` — ASN.1 object identifier; `cipher_alg` принимает соответствующий mbedtls_cipher_type_t.

- [`crypto\mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13534)

  Перевести алгоритм шифрования OID в cipher_type

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13534):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_cipher_alg(input_oid input_cipher_alg)
  ```

  <a id="worked-capi_13cf316e51bfea61"></a>
  **Пример на LMX · `mbedtls_oid_get_cipher_alg`**

  Проверим, успешно ли завершился вызов `mbedtls_oid_get_cipher_alg`.

  ```lm2
  int:
      status := crypto\mbedtls\mbedtls_oid_get_cipher_alg(oid cipher_alg)
      succeeded := status = 0
  ```

  При успехе получим 1. При ошибке исходный код остаётся в `status`, по нему можно уточнить причину.

  **Реализация через макрос:** [oid.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-705) · [тело макроса: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-82)

  Источник: [oid.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-697) · [Адаптер LMX: crypto.lm2:13525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13525) · [oid.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-705) · [Адаптер LMX: crypto.lm2:13525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_13cf316e51bfea61).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
