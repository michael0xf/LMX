# Симметричные шифры

Симметричные шифры — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Симметричное шифрование использует общий секретный ключ. Выберите алгоритм и режим, подготовьте ключ и IV или nonce, затем обработайте данные. Потоковые варианты принимают данные частями; финализация завершает состояние выбранного режима.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/systems_monocypher.lm3) | Шифрование, хеширование, обмен ключами и цифровые подписи. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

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

- [`crypto\crypto_chacha20_djb`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L760)
- [`crypto\crypto_chacha20_h`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L777)
- [`crypto\crypto_chacha20_ietf`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L791)
- [`crypto\crypto_chacha20_x`](../../docs/core_catalog/bindings/systems_monocypher.lm3#L808)
- [`crypto\crypto_core_hchacha20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7534)
- [`crypto\crypto_core_hchacha20_constbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4166)
- [`crypto\crypto_core_hchacha20_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4172)
- [`crypto\crypto_core_hchacha20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4178)
- [`crypto\crypto_core_hchacha20_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4184)
- [`crypto\crypto_stream_chacha20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10447)
- [`crypto\crypto_stream_chacha20_ietf`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10462)
- [`crypto\crypto_stream_chacha20_ietf_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5468)
- [`crypto\crypto_stream_chacha20_ietf_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10477)
- [`crypto\crypto_stream_chacha20_ietf_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5474)
- [`crypto\crypto_stream_chacha20_ietf_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5480)
- [`crypto\crypto_stream_chacha20_ietf_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10489)
- [`crypto\crypto_stream_chacha20_ietf_xor_ic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10505)
- [`crypto\crypto_stream_chacha20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5486)
- [`crypto\crypto_stream_chacha20_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10522)
- [`crypto\crypto_stream_chacha20_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5492)
- [`crypto\crypto_stream_chacha20_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5498)
- [`crypto\crypto_stream_chacha20_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10534)
- [`crypto\crypto_stream_chacha20_xor_ic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10550)
- [`crypto\crypto_stream_xchacha20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10736)
- [`crypto\crypto_stream_xchacha20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5576)
- [`crypto\crypto_stream_xchacha20_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10751)
- [`crypto\crypto_stream_xchacha20_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5582)
- [`crypto\crypto_stream_xchacha20_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5588)
- [`crypto\crypto_stream_xchacha20_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10763)
- [`crypto\crypto_stream_xchacha20_xor_ic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10779)
- [`crypto\mbedtls_chacha20_crypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10701) — Зашифровать или расшифровать данные алгоритмом ChaCha20 с заданными ключом и nonce.
- [`crypto\mbedtls_chacha20_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10718) — Освободить и очистить заданный контекст ChaCha20.
- [`crypto\mbedtls_chacha20_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10730) — Инициализировать заданный контекст ChaCha20.
- [`crypto\mbedtls_chacha20_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9170) — Выполнить самопроверку ChaCha20.
- [`crypto\mbedtls_chacha20_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10742) — Задать ключ шифрования или расшифрования.
- [`crypto\mbedtls_chacha20_starts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10755) — Задать nonce и начальное значение счётчика.
- [`crypto\mbedtls_chacha20_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10769) — Зашифровать или расшифровать данные.

### Salsa20 и XSalsa20

Потоковые операции получают байты ключевого потока или применяют их к данным через XOR.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `n`, `ic` | Ключ — 32 байта. Salsa20 nonce — 8 байтов, XSalsa20 — 24; `ic` задаёт начальный 64-битный номер 64-байтового блока. |
| `m`, `mlen`, `c`, `clen` | Xor читает `m` и пишет столько же байтов `c`; stream без xor записывает `clen` байтов ключевого потока. |
| Core: `in`, `out`, `c` | Core получает `in`[16] и необязательную константу `c`[16]; `out` имеет 64 байта для Salsa20 и 32 для HSalsa20. NULL в `c` выбирает стандартную константу. |

- [`crypto\crypto_core_hsalsa20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7549)
- [`crypto\crypto_core_hsalsa20_constbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4190)
- [`crypto\crypto_core_hsalsa20_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4196)
- [`crypto\crypto_core_hsalsa20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4202)
- [`crypto\crypto_core_hsalsa20_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4208)
- [`crypto\crypto_core_salsa20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7801)
- [`crypto\crypto_core_salsa2012`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7816)
- [`crypto\crypto_core_salsa2012_constbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4244)
- [`crypto\crypto_core_salsa2012_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4250)
- [`crypto\crypto_core_salsa2012_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4256)
- [`crypto\crypto_core_salsa2012_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4262)
- [`crypto\crypto_core_salsa208`](../../docs/core_catalog/bindings/base_libsodium.lm3#L7831)
- [`crypto\crypto_core_salsa208_constbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4268)
- [`crypto\crypto_core_salsa208_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4274)
- [`crypto\crypto_core_salsa208_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4280)
- [`crypto\crypto_core_salsa208_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4286)
- [`crypto\crypto_core_salsa20_constbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4292)
- [`crypto\crypto_core_salsa20_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4298)
- [`crypto\crypto_core_salsa20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4304)
- [`crypto\crypto_core_salsa20_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4310)
- [`crypto\crypto_stream_salsa20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10590)
- [`crypto\crypto_stream_salsa2012`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10605)
- [`crypto\crypto_stream_salsa2012_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5522)
- [`crypto\crypto_stream_salsa2012_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10620)
- [`crypto\crypto_stream_salsa2012_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5528)
- [`crypto\crypto_stream_salsa2012_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5534)
- [`crypto\crypto_stream_salsa2012_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10632)
- [`crypto\crypto_stream_salsa208`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10648)
- [`crypto\crypto_stream_salsa208_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5540)
- [`crypto\crypto_stream_salsa208_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10663)
- [`crypto\crypto_stream_salsa208_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5546)
- [`crypto\crypto_stream_salsa208_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5552)
- [`crypto\crypto_stream_salsa208_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10675)
- [`crypto\crypto_stream_salsa20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5558)
- [`crypto\crypto_stream_salsa20_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10691)
- [`crypto\crypto_stream_salsa20_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5564)
- [`crypto\crypto_stream_salsa20_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5570)
- [`crypto\crypto_stream_salsa20_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10703)
- [`crypto\crypto_stream_salsa20_xor_ic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10719)
- [`crypto\crypto_stream_xsalsa20`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10812)
- [`crypto\crypto_stream_xsalsa20_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5594)
- [`crypto\crypto_stream_xsalsa20_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10827)
- [`crypto\crypto_stream_xsalsa20_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5600)
- [`crypto\crypto_stream_xsalsa20_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5606)
- [`crypto\crypto_stream_xsalsa20_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10839)
- [`crypto\crypto_stream_xsalsa20_xor_ic`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10855)

### Шифрование IP-адресов

Семейство преобразует адреса выбранным ключом; варианты различаются форматом входа и дополнительными параметрами.

| Аргументы | Назначение и применение |
| --- | --- |
| `in`, `out` | `in` содержит исходное двоичное представление IP-адреса или шифротекст; `out` получает преобразованное представление. Направление выбирается encrypt/decrypt. |
| `k`, `t` | `k` — ключ выбранного варианта IPcrypt; ND/NDX encrypt дополнительно получает tweak `t`. Размеры key/input/output/tweak берутся у соответствующих size-функций. |

- [`crypto\crypto_ipcrypt_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4466)
- [`crypto\crypto_ipcrypt_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8274)
- [`crypto\crypto_ipcrypt_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8288)
- [`crypto\crypto_ipcrypt_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4472)
- [`crypto\crypto_ipcrypt_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8302)
- [`crypto\crypto_ipcrypt_nd_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8314)
- [`crypto\crypto_ipcrypt_nd_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8328)
- [`crypto\crypto_ipcrypt_nd_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4478)
- [`crypto\crypto_ipcrypt_nd_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4484)
- [`crypto\crypto_ipcrypt_nd_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8343)
- [`crypto\crypto_ipcrypt_nd_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4490)
- [`crypto\crypto_ipcrypt_nd_tweakbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4496)
- [`crypto\crypto_ipcrypt_ndx_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8355)
- [`crypto\crypto_ipcrypt_ndx_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8369)
- [`crypto\crypto_ipcrypt_ndx_inputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4502)
- [`crypto\crypto_ipcrypt_ndx_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4508)
- [`crypto\crypto_ipcrypt_ndx_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8384)
- [`crypto\crypto_ipcrypt_ndx_outputbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4514)
- [`crypto\crypto_ipcrypt_ndx_tweakbytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4520)
- [`crypto\crypto_ipcrypt_pfx_bytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4526)
- [`crypto\crypto_ipcrypt_pfx_decrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8396)
- [`crypto\crypto_ipcrypt_pfx_encrypt`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8410)
- [`crypto\crypto_ipcrypt_pfx_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L4532)
- [`crypto\crypto_ipcrypt_pfx_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L8424)

### Генерация ключевого потока

Функции получают поток байтов или объединяют его с сообщением через XOR.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `n` | Ключ и nonce выбранного libsodium stream primitive; размеры возвращают keybytes и noncebytes. |
| `c`, `clen`, `m`, `mlen` | `crypto_stream` записывает `clen` байтов ключевого потока в `c`; `crypto_stream_xor` читает `m` и записывает `mlen` преобразованных байтов в `c`. |

- [`crypto\crypto_stream`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10432)
- [`crypto\crypto_stream_keybytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5504)
- [`crypto\crypto_stream_keygen`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10567)
- [`crypto\crypto_stream_messagebytes_max`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5510)
- [`crypto\crypto_stream_noncebytes`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5516)
- [`crypto\crypto_stream_primitive`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10579)
- [`crypto\crypto_stream_xor`](../../docs/core_catalog/bindings/base_libsodium.lm3#L10796)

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

- [`crypto\mbedtls_aes_crypt_cbc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9464) — Зашифровать или расшифровать полные блоки AES-CBC.
- [`crypto\mbedtls_aes_crypt_cfb128`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9481) — Выполнить шифрование или расшифрование AES-CFB128.
- [`crypto\mbedtls_aes_crypt_cfb8`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9499) — Выполнить шифрование или расшифрование AES-CFB8.
- [`crypto\mbedtls_aes_crypt_ctr`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9516) — Выполнить шифрование или расшифрование AES-CTR.
- [`crypto\mbedtls_aes_crypt_ecb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9534) — Зашифровать или расшифровать один блок AES.
- [`crypto\mbedtls_aes_crypt_ofb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9549) — Выполнить шифрование или расшифрование AES-OFB с обратной связью по выходу.
- [`crypto\mbedtls_aes_crypt_xts`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9566) — Зашифровать или расшифровать целую единицу данных XTS алгоритмом AES-XTS.
- [`crypto\mbedtls_aes_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9583) — Освободить и очистить заданный контекст AES.
- [`crypto\mbedtls_aes_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9595) — Инициализировать заданный контекст AES.
- [`crypto\mbedtls_aes_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9607)
- [`crypto\mbedtls_aes_setkey_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9619) — Задать ключ расшифрования.
- [`crypto\mbedtls_aes_setkey_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9633) — Задать ключ шифрования.
- [`crypto\mbedtls_aes_xts_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9647) — Освободить и очистить заданный контекст AES XTS.
- [`crypto\mbedtls_aes_xts_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9659) — Инициализировать заданный контекст AES XTS.
- [`crypto\mbedtls_aes_xts_setkey_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9671) — Подготовить контекст XTS к расшифрованию и задать ключ.
- [`crypto\mbedtls_aes_xts_setkey_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9685) — Подготовить контекст XTS к шифрованию и задать ключ.
- [`crypto\mbedtls_internal_aes_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14004) — Расшифровать блок AES.
- [`crypto\mbedtls_internal_aes_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L14018) — Зашифровать блок AES.
- [`crypto\sodium_runtime_has_aesni`](../../docs/core_catalog/bindings/base_libsodium.lm3#L5715)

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

- [`crypto\mbedtls_aria_crypt_cbc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9699) — Зашифровать или расшифровать полные блоки ARIA-CBC.
- [`crypto\mbedtls_aria_crypt_cfb128`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9716) — Выполнить шифрование или расшифрование ARIA-CFB128.
- [`crypto\mbedtls_aria_crypt_ctr`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9734) — Выполнить шифрование или расшифрование ARIA-CTR.
- [`crypto\mbedtls_aria_crypt_ecb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9752) — Зашифровать или расшифровать один блок ARIA.
- [`crypto\mbedtls_aria_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9766) — Освободить и очистить заданный контекст ARIA.
- [`crypto\mbedtls_aria_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9778) — Инициализировать заданный контекст ARIA.
- [`crypto\mbedtls_aria_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9138)
- [`crypto\mbedtls_aria_setkey_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9790) — Задать ключ расшифрования.
- [`crypto\mbedtls_aria_setkey_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9804) — Задать ключ шифрования.
- [`crypto\mbedtls_cipher_info_has_variable_iv_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11296) — Вернуть ненулевое значение, если размер вектора инициализации данного шифра может меняться.
- [`crypto\mbedtls_cipher_info_has_variable_key_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11308) — Вернуть ненулевое значение, если длина ключа данного шифра может меняться.

### Camellia

После задания ключа выбранный режим обрабатывает блоки сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key`, `keybits` | Контекст Camellia подготавливается ключом: `keybits` = 128, 192 или 256 бит.  |
| `mode`, `input`, `output`, `length` | `mode` выбирает encrypt/decrypt. ECB читает и записывает 16 байт; CBC получает `length`, кратную 16. Потоковые режимы задают длину в байтах. |
| `iv`, `iv_off` | `iv` содержит 16 байт; режимы с `iv_off` сохраняют позицию 0…15 и обновлённый `iv` между частями сообщения. |
| `nonce_counter`, `stream_block`, `nc_off` | CTR использует два 16-байтовых рабочих буфера и offset 0…15. Первый вызов начинает с `nc_off` = 0; продолжение сохраняет все три значения. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_camellia_crypt_cbc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10383) — Зашифровать или расшифровать буфер в режиме CAMELLIA-CBC.
- [`crypto\mbedtls_camellia_crypt_cfb128`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10400) — Зашифровать или расшифровать буфер в режиме CAMELLIA-CFB128.
- [`crypto\mbedtls_camellia_crypt_ctr`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10418) — Зашифровать или расшифровать буфер в режиме CAMELLIA-CTR.
- [`crypto\mbedtls_camellia_crypt_ecb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10436) — Зашифровать или расшифровать блок в режиме CAMELLIA-ECB.
- [`crypto\mbedtls_camellia_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10451) — Очистить контекст CAMELLIA.
- [`crypto\mbedtls_camellia_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10463) — Инициализировать контекст CAMELLIA.
- [`crypto\mbedtls_camellia_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L9154)
- [`crypto\mbedtls_camellia_setkey_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10475) — Подготовить ключи раундов CAMELLIA для расшифрования.
- [`crypto\mbedtls_camellia_setkey_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10489) — Подготовить ключи раундов CAMELLIA для шифрования.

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

- [`crypto\mbedtls_cipher_check_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L10959) — Проверить тег подлинности шифра AEAD.
- [`crypto\mbedtls_cipher_crypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11043) — Зашифровать или расшифровать данные за один вызов для любого шифра, кроме AEAD.
- [`crypto\mbedtls_cipher_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11061) — Завершить операцию шифра.
- [`crypto\mbedtls_cipher_finish_padded`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11075) — Завершить операцию шифра.
- [`crypto\mbedtls_cipher_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11090) — Освободить и очистить данные выбранного шифра в `ctx`.
- [`crypto\mbedtls_cipher_get_block_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11102) — Получить размер блока заданного шифра в байтах.
- [`crypto\mbedtls_cipher_get_cipher_mode`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11114) — Получить режим работы шифра.
- [`crypto\mbedtls_cipher_get_iv_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11126) — Получить размер вектора инициализации или nonce шифра в байтах.
- [`crypto\mbedtls_cipher_get_key_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11138) — Получить длину ключа шифра.
- [`crypto\mbedtls_cipher_get_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11150) — Получить имя заданного шифра строкой.
- [`crypto\mbedtls_cipher_get_operation`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11162) — Получить выполняемую операцию заданного шифра.
- [`crypto\mbedtls_cipher_get_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11174) — Получить тип заданного шифра.
- [`crypto\mbedtls_cipher_info_from_string`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11186) — Получить сведения о шифре по его имени.
- [`crypto\mbedtls_cipher_info_from_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11198) — Получить сведения о шифре по его типу.
- [`crypto\mbedtls_cipher_info_from_values`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11210) — Получить сведения о шифре по его идентификатору, размеру ключа и режиму.
- [`crypto\mbedtls_cipher_info_get_block_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11224) — Получить размер блока в байтах из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_info_get_iv_size`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11236) — Получить размер вектора инициализации или nonce в байтах из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_info_get_key_bitlen`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11248) — Получить размер ключа из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_info_get_mode`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11260) — Получить режим работы из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_info_get_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11272) — Получить понятное человеку название из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_info_get_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11284) — Получить идентификатор из структуры сведений о шифре.
- [`crypto\mbedtls_cipher_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11320) — Инициализировать `ctx` со значением `NONE`.
- [`crypto\mbedtls_cipher_list`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11332) — Получить список шифров, поддерживаемых общим модулем шифрования.
- [`crypto\mbedtls_cipher_reset`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11343) — Сбросить состояние шифра.
- [`crypto\mbedtls_cipher_set_iv`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11355)
- [`crypto\mbedtls_cipher_set_padding_mode`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11369) — Задать способ заполнения для режимов шифрования, использующих заполнение.
- [`crypto\mbedtls_cipher_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11382) — Задать ключ для данного контекста.
- [`crypto\mbedtls_cipher_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11397) — Подготовить контекст шифра к работе с заданным криптографическим примитивом.
- [`crypto\mbedtls_cipher_setup_psa`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11410)
- [`crypto\mbedtls_cipher_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11424) — Передать следующую порцию данных шифру.
- [`crypto\mbedtls_cipher_update_ad`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11440) — Добавить дополнительные данные для шифра AEAD.
- [`crypto\mbedtls_cipher_write_tag`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11454) — Записать тег подлинности шифра AEAD.
- [`crypto\psa_can_do_cipher`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21721) — Проверить, готова ли PSA работать с данным шифром.
- [`crypto\psa_cipher_abort`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21746) — Прервать операцию шифрования.
- [`crypto\psa_cipher_decrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21758) — Расшифровать сообщение симметричным шифром.
- [`crypto\psa_cipher_decrypt_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21776) — Задать ключ для поэтапного симметричного расшифрования.
- [`crypto\psa_cipher_encrypt`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21790) — Зашифровать сообщение симметричным шифром.
- [`crypto\psa_cipher_encrypt_setup`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21808) — Задать ключ для поэтапного симметричного шифрования.
- [`crypto\psa_cipher_finish`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21822) — Завершить шифрование или расшифрование сообщения.
- [`crypto\psa_cipher_generate_iv`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21837) — Сгенерировать вектор инициализации IV для симметричного шифрования.
- [`crypto\psa_cipher_operation_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21852)
- [`crypto\psa_cipher_set_iv`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21863) — Задать вектор инициализации для симметричного шифрования или расшифрования.
- [`crypto\psa_cipher_update`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21877) — Зашифровать или расшифровать фрагмент сообщения в активной операции.
- [`crypto\apr_crypto_block_cleanup`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3750) — Очистить контекст шифрования и расшифрования.
- [`crypto\apr_crypto_block_decrypt`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3762) — Расшифровать данные из `in` и записать в `out`.
- [`crypto\apr_crypto_block_decrypt_finish`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3778) — Расшифровать последний блок и записать в `out`.
- [`crypto\apr_crypto_block_decrypt_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3792) — Инициализировать контекст расшифрования произвольных данных заданным ключом.
- [`crypto\apr_crypto_block_encrypt`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3808) — Зашифровать данные из `in` и записать в `out`.
- [`crypto\apr_crypto_block_encrypt_finish`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3824) — Зашифровать последний блок и записать в `out`.
- [`crypto\apr_crypto_block_encrypt_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3838) — Инициализировать контекст шифрования произвольных данных заданным ключом.

### DES и Triple DES

Семейство содержит подготовку ключей, проверку их свойств и обработку блоков.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `key` | DES использует ключ из 8 байт; 2-`key` Triple DES — `key`[16], 3-`key` — `key`[24]. Setkey подготавливает context к encrypt/decrypt. |
| `input`, `output`, `mode`, `length`, `iv` | ECB обрабатывает 8 байтов; CBC получает `length`, кратную 8, и изменяемый `iv`[8]. `mode` выбирает направление. |
| `SK`, `verbose` | Низкоуровневый setkey записывает schedule в `SK`; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_des3_crypt_cbc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11658) — Зашифровать или расшифровать буфер в режиме 3DES-CBC.
- [`crypto\mbedtls_des3_crypt_ecb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11675) — Зашифровать или расшифровать блок в режиме 3DES-ECB.
- [`crypto\mbedtls_des3_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11689)
- [`crypto\mbedtls_des3_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11701)
- [`crypto\mbedtls_des3_set2key_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11713) — Подготовить 112-битные ключи раундов Triple-DES для расшифрования.
- [`crypto\mbedtls_des3_set2key_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11726) — Подготовить 112-битные ключи раундов Triple-DES для шифрования.
- [`crypto\mbedtls_des3_set3key_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11739) — Подготовить 168-битные ключи раундов Triple-DES для расшифрования.
- [`crypto\mbedtls_des3_set3key_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11752) — Подготовить 168-битные ключи раундов Triple-DES для шифрования.
- [`crypto\mbedtls_des_crypt_cbc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11765) — Зашифровать или расшифровать буфер в режиме DES-CBC.
- [`crypto\mbedtls_des_crypt_ecb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11782) — Зашифровать или расшифровать блок в режиме DES-ECB.
- [`crypto\mbedtls_des_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11796)
- [`crypto\mbedtls_des_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11808)
- [`crypto\mbedtls_des_key_check_key_parity`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11820) — Проверить нечётный паритет ключа.
- [`crypto\mbedtls_des_key_check_weak`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11832) — Проверить, что ключ DES не является слабым или полуслабым.
- [`crypto\mbedtls_des_key_set_parity`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11844) — Установить нечётный паритет заданного ключа.
- [`crypto\mbedtls_des_self_test`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11856)
- [`crypto\mbedtls_des_setkey`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11868)
- [`crypto\mbedtls_des_setkey_dec`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11881) — Подготовить расписание 56-битного ключа DES для расшифрования.
- [`crypto\mbedtls_des_setkey_enc`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L11894) — Подготовить расписание 56-битного ключа DES для шифрования.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`oid` — ASN.1 object identifier; `cipher_alg` принимает соответствующий mbedtls_cipher_type_t.

- [`crypto\mbedtls_oid_get_cipher_alg`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L15667) — Получить `cipher_type` по OID алгоритма шифрования.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
