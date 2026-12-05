# Симметричные шифры

Симметричные шифры — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Симметричное шифрование использует общий секретный ключ. Выберите алгоритм и режим, подготовьте ключ и IV или nonce, затем обработайте данные. Потоковые варианты принимают данные частями; финализация завершает состояние выбранного режима.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L26054) | Шифрование, хеширование, обмен ключами и цифровые подписи. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L105) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`crypto\crypto_chacha20_djb`](../../docs/core_catalog/bindings/crypto.lm2#L27562)
- [`crypto\crypto_chacha20_h`](../../docs/core_catalog/bindings/crypto.lm2#L27563)
- [`crypto\crypto_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L27564)
- [`crypto\crypto_chacha20_x`](../../docs/core_catalog/bindings/crypto.lm2#L27565)
- [`crypto\crypto_core_hchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L27587)
- [`crypto\crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27588)
- [`crypto\crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27589)
- [`crypto\crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27590)
- [`crypto\crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27591)
- [`crypto\crypto_stream_chacha20`](../../docs/core_catalog/bindings/crypto.lm2#L28055)
- [`crypto\crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/crypto.lm2#L28056)
- [`crypto\crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28057)
- [`crypto\crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28058)
- [`crypto\crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28059)
- [`crypto\crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28060)
- [`crypto\crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28061)
- [`crypto\crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L28062)
- [`crypto\crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28063)
- [`crypto\crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28064)
- [`crypto\crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28065)
- [`crypto\crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28066)
- [`crypto\crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28067)
- [`crypto\crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L28068)
- [`crypto\crypto_stream_xchacha20`](../../docs/core_catalog/bindings/crypto.lm2#L28093)
- [`crypto\crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28094)
- [`crypto\crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28095)
- [`crypto\crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28096)
- [`crypto\crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28097)
- [`crypto\crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28098)
- [`crypto\crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L28099)
- [`crypto\mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L28251) — Зашифровать или расшифровать данные алгоритмом ChaCha20 с заданными ключом и nonce.
- [`crypto\mbedtls_chacha20_free`](../../docs/core_catalog/bindings/crypto.lm2#L28252) — Освободить и очистить заданный контекст ChaCha20.
- [`crypto\mbedtls_chacha20_init`](../../docs/core_catalog/bindings/crypto.lm2#L28253) — Инициализировать заданный контекст ChaCha20.
- [`crypto\mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28254) — Выполнить самопроверку ChaCha20.
- [`crypto\mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L28255) — Задать ключ шифрования или расшифрования.
- [`crypto\mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/crypto.lm2#L28256) — Задать nonce и начальное значение счётчика.
- [`crypto\mbedtls_chacha20_update`](../../docs/core_catalog/bindings/crypto.lm2#L28257) — Зашифровать или расшифровать данные.

### Salsa20 и XSalsa20

Потоковые операции получают байты ключевого потока или применяют их к данным через XOR.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `n`, `ic` | Ключ — 32 байта. Salsa20 nonce — 8 байтов, XSalsa20 — 24; `ic` задаёт начальный 64-битный номер 64-байтового блока. |
| `m`, `mlen`, `c`, `clen` | Xor читает `m` и пишет столько же байтов `c`; stream без xor записывает `clen` байтов ключевого потока. |
| Core: `in`, `out`, `c` | Core получает `in`[16] и необязательную константу `c`[16]; `out` имеет 64 байта для Salsa20 и 32 для HSalsa20. NULL в `c` выбирает стандартную константу. |

- [`crypto\crypto_core_hsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L27592)
- [`crypto\crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27593)
- [`crypto\crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27594)
- [`crypto\crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27595)
- [`crypto\crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27596)
- [`crypto\crypto_core_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L27620)
- [`crypto\crypto_core_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L27621)
- [`crypto\crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27622)
- [`crypto\crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27623)
- [`crypto\crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27624)
- [`crypto\crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27625)
- [`crypto\crypto_core_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L27626)
- [`crypto\crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27627)
- [`crypto\crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27628)
- [`crypto\crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27629)
- [`crypto\crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27630)
- [`crypto\crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27631)
- [`crypto\crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27632)
- [`crypto\crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27633)
- [`crypto\crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27634)
- [`crypto\crypto_stream_salsa20`](../../docs/core_catalog/bindings/crypto.lm2#L28074)
- [`crypto\crypto_stream_salsa2012`](../../docs/core_catalog/bindings/crypto.lm2#L28075)
- [`crypto\crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28076)
- [`crypto\crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28077)
- [`crypto\crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28078)
- [`crypto\crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28079)
- [`crypto\crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28080)
- [`crypto\crypto_stream_salsa208`](../../docs/core_catalog/bindings/crypto.lm2#L28081)
- [`crypto\crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28082)
- [`crypto\crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28083)
- [`crypto\crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28084)
- [`crypto\crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28085)
- [`crypto\crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28086)
- [`crypto\crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28087)
- [`crypto\crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28088)
- [`crypto\crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28089)
- [`crypto\crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28090)
- [`crypto\crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28091)
- [`crypto\crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L28092)
- [`crypto\crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/crypto.lm2#L28101)
- [`crypto\crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28102)
- [`crypto\crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28103)
- [`crypto\crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28104)
- [`crypto\crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28105)
- [`crypto\crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28106)
- [`crypto\crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/crypto.lm2#L28107)

### Шифрование IP-адресов

Семейство преобразует адреса выбранным ключом; варианты различаются форматом входа и дополнительными параметрами.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `out` | `in` содержит исходное двоичное представление IP-адреса или шифротекст; `out` получает преобразованное представление. Направление выбирается encrypt/decrypt. |
| `k`, `t` | `k` — ключ выбранного варианта IPcrypt; ND/NDX encrypt дополнительно получает tweak `t`. Размеры key/input/output/tweak берутся у соответствующих size-функций. |

- [`crypto\crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27715)
- [`crypto\crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27716)
- [`crypto\crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27717)
- [`crypto\crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27718)
- [`crypto\crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27719)
- [`crypto\crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27720)
- [`crypto\crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27721)
- [`crypto\crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27722)
- [`crypto\crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27723)
- [`crypto\crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27724)
- [`crypto\crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27725)
- [`crypto\crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27726)
- [`crypto\crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27727)
- [`crypto\crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27728)
- [`crypto\crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27729)
- [`crypto\crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27730)
- [`crypto\crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27731)
- [`crypto\crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27732)
- [`crypto\crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/crypto.lm2#L27733)
- [`crypto\crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L27734)
- [`crypto\crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27735)
- [`crypto\crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27736)
- [`crypto\crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L27737)
- [`crypto\crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L27738)

### Генерация ключевого потока

Функции получают поток байтов или объединяют его с сообщением через XOR.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `n` | Ключ и nonce выбранного libsodium stream primitive; размеры возвращают keybytes и noncebytes. |
| `c`, `clen`, `m`, `mlen` | `crypto_stream` записывает `clen` байтов ключевого потока в `c`; `crypto_stream_xor` читает `m` и записывает `mlen` преобразованных байтов в `c`. |

- [`crypto\crypto_stream`](../../docs/core_catalog/bindings/crypto.lm2#L28054)
- [`crypto\crypto_stream_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L28069)
- [`crypto\crypto_stream_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L28070)
- [`crypto\crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L28071)
- [`crypto\crypto_stream_noncebytes`](../../docs/core_catalog/bindings/crypto.lm2#L28072)
- [`crypto\crypto_stream_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L28073)
- [`crypto\crypto_stream_xor`](../../docs/core_catalog/bindings/crypto.lm2#L28100)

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

- [`crypto\mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L28164) — Зашифровать или расшифровать полные блоки AES-CBC.
- [`crypto\mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L28165) — Выполнить шифрование или расшифрование AES-CFB128.
- [`crypto\mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/crypto.lm2#L28166) — Выполнить шифрование или расшифрование AES-CFB8.
- [`crypto\mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L28167) — Выполнить шифрование или расшифрование AES-CTR.
- [`crypto\mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L28168) — Зашифровать или расшифровать один блок AES.
- [`crypto\mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/crypto.lm2#L28169) — Выполнить шифрование или расшифрование AES-OFB с обратной связью по выходу.
- [`crypto\mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/crypto.lm2#L28170) — Зашифровать или расшифровать целую единицу данных XTS алгоритмом AES-XTS.
- [`crypto\mbedtls_aes_free`](../../docs/core_catalog/bindings/crypto.lm2#L28171) — Освободить и очистить заданный контекст AES.
- [`crypto\mbedtls_aes_init`](../../docs/core_catalog/bindings/crypto.lm2#L28172) — Инициализировать заданный контекст AES.
- [`crypto\mbedtls_aes_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28173)
- [`crypto\mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28174) — Задать ключ расшифрования.
- [`crypto\mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28175) — Задать ключ шифрования.
- [`crypto\mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/crypto.lm2#L28176) — Освободить и очистить заданный контекст AES XTS.
- [`crypto\mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/crypto.lm2#L28177) — Инициализировать заданный контекст AES XTS.
- [`crypto\mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28178) — Подготовить контекст XTS к расшифрованию и задать ключ.
- [`crypto\mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28179) — Подготовить контекст XTS к шифрованию и задать ключ.
- [`crypto\mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28488) — Расшифровать блок AES.
- [`crypto\mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28489) — Зашифровать блок AES.
- [`crypto\runtime_has_aesni`](../../docs/core_catalog/bindings/crypto.lm2#L28961)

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

- [`crypto\mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L28180) — Зашифровать или расшифровать полные блоки ARIA-CBC.
- [`crypto\mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L28181) — Выполнить шифрование или расшифрование ARIA-CFB128.
- [`crypto\mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L28182) — Выполнить шифрование или расшифрование ARIA-CTR.
- [`crypto\mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L28183) — Зашифровать или расшифровать один блок ARIA.
- [`crypto\mbedtls_aria_free`](../../docs/core_catalog/bindings/crypto.lm2#L28184) — Освободить и очистить заданный контекст ARIA.
- [`crypto\mbedtls_aria_init`](../../docs/core_catalog/bindings/crypto.lm2#L28185) — Инициализировать заданный контекст ARIA.
- [`crypto\mbedtls_aria_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28186)
- [`crypto\mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28187) — Задать ключ расшифрования.
- [`crypto\mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28188) — Задать ключ шифрования.
- [`crypto\mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L28296) — Вернуть ненулевое значение, если размер вектора инициализации данного шифра может меняться.
- [`crypto\mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L28297) — Вернуть ненулевое значение, если длина ключа данного шифра может меняться.

### Camellia

После задания ключа выбранный режим обрабатывает блоки сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key`, `keybits` | Контекст Camellia подготавливается ключом: `keybits` = 128, 192 или 256 бит.  |
| `mode`, `input`, `output`, `length` | `mode` выбирает encrypt/decrypt. ECB читает и записывает 16 байт; CBC получает `length`, кратную 16. Потоковые режимы задают длину в байтах. |
| `iv`, `iv_off` | `iv` содержит 16 байт; режимы с `iv_off` сохраняют позицию 0…15 и обновлённый `iv` между частями сообщения. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR использует два 16-байтовых рабочих буфера и offset 0…15. Первый вызов начинает с `nc_off` = 0; продолжение сохраняет все три значения. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L28229) — Зашифровать или расшифровать буфер в режиме CAMELLIA-CBC.
- [`crypto\mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/crypto.lm2#L28230) — Зашифровать или расшифровать буфер в режиме CAMELLIA-CFB128.
- [`crypto\mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/crypto.lm2#L28231) — Зашифровать или расшифровать буфер в режиме CAMELLIA-CTR.
- [`crypto\mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L28232) — Зашифровать или расшифровать блок в режиме CAMELLIA-ECB.
- [`crypto\mbedtls_camellia_free`](../../docs/core_catalog/bindings/crypto.lm2#L28233) — Очистить контекст CAMELLIA.
- [`crypto\mbedtls_camellia_init`](../../docs/core_catalog/bindings/crypto.lm2#L28234) — Инициализировать контекст CAMELLIA.
- [`crypto\mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28235)
- [`crypto\mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28236) — Подготовить ключи раундов CAMELLIA для расшифрования.
- [`crypto\mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28237) — Подготовить ключи раундов CAMELLIA для шифрования.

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

- [`crypto\mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/crypto.lm2#L28270) — Проверить тег подлинности шифра AEAD.
- [`crypto\mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/crypto.lm2#L28276) — Зашифровать или расшифровать данные за один вызов для любого шифра, кроме AEAD.
- [`crypto\mbedtls_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28277) — Завершить операцию шифра.
- [`crypto\mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/crypto.lm2#L28278) — Завершить операцию шифра.
- [`crypto\mbedtls_cipher_free`](../../docs/core_catalog/bindings/crypto.lm2#L28279) — Освободить и очистить данные выбранного шифра в `ctx`.
- [`crypto\mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L28280) — Получить размер блока заданного шифра в байтах.
- [`crypto\mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/crypto.lm2#L28281) — Получить режим работы шифра.
- [`crypto\mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L28282) — Получить размер вектора инициализации или nonce шифра в байтах.
- [`crypto\mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L28283) — Получить длину ключа шифра.
- [`crypto\mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L28284) — Получить имя заданного шифра строкой.
- [`crypto\mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/crypto.lm2#L28285) — Получить выполняемую операцию заданного шифра.
- [`crypto\mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L28286) — Получить тип заданного шифра.
- [`crypto\mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/crypto.lm2#L28287) — Получить сведения о шифре по его имени.
- [`crypto\mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/crypto.lm2#L28288) — Получить сведения о шифре по его типу.
- [`crypto\mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/crypto.lm2#L28289) — Получить сведения о шифре по его идентификатору, размеру ключа и режиму.
- [`crypto\mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/crypto.lm2#L28290) — Получить размер блока в байтах из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/crypto.lm2#L28291) — Получить размер вектора инициализации или nonce в байтах из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L28292) — Получить размер ключа из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/crypto.lm2#L28293) — Получить режим работы из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/crypto.lm2#L28294) — Получить понятное человеку название из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/crypto.lm2#L28295) — Получить идентификатор из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_init`](../../docs/core_catalog/bindings/crypto.lm2#L28298) — Инициализировать `ctx` со значением `NONE`.
- [`crypto\mbedtls_cipher_list`](../../docs/core_catalog/bindings/crypto.lm2#L28299) — Получить список шифров, поддерживаемых общим модулем шифрования.
- [`crypto\mbedtls_cipher_reset`](../../docs/core_catalog/bindings/crypto.lm2#L28300) — Сбросить состояние шифра.
- [`crypto\mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L28301)
- [`crypto\mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/crypto.lm2#L28302) — Задать способ заполнения для режимов шифрования, использующих заполнение.
- [`crypto\mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L28303) — Задать ключ для данного контекста.
- [`crypto\mbedtls_cipher_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28304) — Подготовить контекст шифра к работе с заданным криптографическим примитивом.
- [`crypto\mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/crypto.lm2#L28305)
- [`crypto\mbedtls_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L28306) — Передать следующую порцию данных шифру.
- [`crypto\mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/crypto.lm2#L28307) — Добавить дополнительные данные для шифра AEAD.
- [`crypto\mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L28308) — Записать тег подлинности шифра AEAD.
- [`crypto\psa_can_do_cipher`](../../docs/core_catalog/bindings/crypto.lm2#L28830) — Проверить, готова ли PSA работать с данным шифром.
- [`crypto\psa_cipher_abort`](../../docs/core_catalog/bindings/crypto.lm2#L28832) — Прервать операцию шифрования.
- [`crypto\psa_cipher_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28833) — Расшифровать сообщение симметричным шифром.
- [`crypto\psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28834) — Задать ключ для поэтапного симметричного расшифрования.
- [`crypto\psa_cipher_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L28835) — Зашифровать сообщение симметричным шифром.
- [`crypto\psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/crypto.lm2#L28836) — Задать ключ для поэтапного симметричного шифрования.
- [`crypto\psa_cipher_finish`](../../docs/core_catalog/bindings/crypto.lm2#L28837) — Завершить шифрование или расшифрование сообщения.
- [`crypto\psa_cipher_generate_iv`](../../docs/core_catalog/bindings/crypto.lm2#L28838) — Сгенерировать вектор инициализации IV для симметричного шифрования.
- [`crypto\psa_cipher_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L28839)
- [`crypto\psa_cipher_set_iv`](../../docs/core_catalog/bindings/crypto.lm2#L28840) — Задать вектор инициализации для симметричного шифрования или расшифрования.
- [`crypto\psa_cipher_update`](../../docs/core_catalog/bindings/crypto.lm2#L28841) — Зашифровать или расшифровать фрагмент сообщения в активной операции.
- [`crypto\crypto_block_cleanup`](../../docs/core_catalog/bindings/crypto.lm2#L27490) — Очистить контекст шифрования и расшифрования.
- [`crypto\crypto_block_decrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27491) — Расшифровать данные из `in` и записать в `out`.
- [`crypto\crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L27492) — Расшифровать последний блок и записать в `out`.
- [`crypto\crypto_block_decrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L27493) — Инициализировать контекст расшифрования произвольных данных заданным ключом.
- [`crypto\crypto_block_encrypt`](../../docs/core_catalog/bindings/crypto.lm2#L27494) — Зашифровать данные из `in` и записать в `out`.
- [`crypto\crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/crypto.lm2#L27495) — Зашифровать последний блок и записать в `out`.
- [`crypto\crypto_block_encrypt_init`](../../docs/core_catalog/bindings/crypto.lm2#L27496) — Инициализировать контекст шифрования произвольных данных заданным ключом.

### DES и Triple DES

Семейство содержит подготовку ключей, проверку их свойств и обработку блоков.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key` | DES использует ключ из 8 байт; 2-`key` Triple DES — `key`[16], 3-`key` — `key`[24]. Setkey подготавливает context к encrypt/decrypt. |
| `input`, `output`, `mode`, `length`, `iv` | ECB обрабатывает 8 байтов; CBC получает `length`, кратную 8, и изменяемый `iv`[8]. `mode` выбирает направление. |
| `SK`, `verbose` | Низкоуровневый setkey записывает schedule в `SK`; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L28326) — Зашифровать или расшифровать буфер в режиме 3DES-CBC.
- [`crypto\mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L28327) — Зашифровать или расшифровать блок в режиме 3DES-ECB.
- [`crypto\mbedtls_des3_free`](../../docs/core_catalog/bindings/crypto.lm2#L28328)
- [`crypto\mbedtls_des3_init`](../../docs/core_catalog/bindings/crypto.lm2#L28329)
- [`crypto\mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28330) — Подготовить 112-битные ключи раундов Triple-DES для расшифрования.
- [`crypto\mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28331) — Подготовить 112-битные ключи раундов Triple-DES для шифрования.
- [`crypto\mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28332) — Подготовить 168-битные ключи раундов Triple-DES для расшифрования.
- [`crypto\mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28333) — Подготовить 168-битные ключи раундов Triple-DES для шифрования.
- [`crypto\mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/crypto.lm2#L28334) — Зашифровать или расшифровать буфер в режиме DES-CBC.
- [`crypto\mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/crypto.lm2#L28335) — Зашифровать или расшифровать блок в режиме DES-ECB.
- [`crypto\mbedtls_des_free`](../../docs/core_catalog/bindings/crypto.lm2#L28336)
- [`crypto\mbedtls_des_init`](../../docs/core_catalog/bindings/crypto.lm2#L28337)
- [`crypto\mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/crypto.lm2#L28338) — Проверить нечётный паритет ключа.
- [`crypto\mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/crypto.lm2#L28339) — Проверить, что ключ DES не является слабым или полуслабым.
- [`crypto\mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/crypto.lm2#L28340) — Установить нечётный паритет заданного ключа.
- [`crypto\mbedtls_des_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28341)
- [`crypto\mbedtls_des_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L28342)
- [`crypto\mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/crypto.lm2#L28343) — Подготовить расписание 56-битного ключа DES для расшифрования.
- [`crypto\mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/crypto.lm2#L28344) — Подготовить расписание 56-битного ключа DES для шифрования.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`oid` — ASN.1 object identifier; `cipher_alg` принимает соответствующий mbedtls_cipher_type_t.

- [`crypto\mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28607) — Получить `cipher_type` по OID алгоритма шифрования.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
