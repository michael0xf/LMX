# Симметричные шифры

Симметричные шифры — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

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

- `crypto\crypto_chacha20_djb`
- `crypto\crypto_chacha20_h`
- `crypto\crypto_chacha20_ietf`
- `crypto\crypto_chacha20_x`
- `crypto\crypto_core_hchacha20`
- `crypto\crypto_core_hchacha20_constbytes`
- `crypto\crypto_core_hchacha20_inputbytes`
- `crypto\crypto_core_hchacha20_keybytes`
- `crypto\crypto_core_hchacha20_outputbytes`
- `crypto\crypto_stream_chacha20`
- `crypto\crypto_stream_chacha20_ietf`
- `crypto\crypto_stream_chacha20_ietf_keybytes`
- `crypto\crypto_stream_chacha20_ietf_keygen`
- `crypto\crypto_stream_chacha20_ietf_messagebytes_max`
- `crypto\crypto_stream_chacha20_ietf_noncebytes`
- `crypto\crypto_stream_chacha20_ietf_xor`
- `crypto\crypto_stream_chacha20_ietf_xor_ic`
- `crypto\crypto_stream_chacha20_keybytes`
- `crypto\crypto_stream_chacha20_keygen`
- `crypto\crypto_stream_chacha20_messagebytes_max`
- `crypto\crypto_stream_chacha20_noncebytes`
- `crypto\crypto_stream_chacha20_xor`
- `crypto\crypto_stream_chacha20_xor_ic`
- `crypto\crypto_stream_xchacha20`
- `crypto\crypto_stream_xchacha20_keybytes`
- `crypto\crypto_stream_xchacha20_keygen`
- `crypto\crypto_stream_xchacha20_messagebytes_max`
- `crypto\crypto_stream_xchacha20_noncebytes`
- `crypto\crypto_stream_xchacha20_xor`
- `crypto\crypto_stream_xchacha20_xor_ic`
- `crypto\mbedtls_chacha20_crypt` — Зашифровать или расшифровать данные алгоритмом ChaCha20 с заданными ключом и nonce.
- `crypto\mbedtls_chacha20_free` — Освободить и очистить заданный контекст ChaCha20.
- `crypto\mbedtls_chacha20_init` — Инициализировать заданный контекст ChaCha20.
- `crypto\mbedtls_chacha20_self_test` — Выполнить самопроверку ChaCha20.
- `crypto\mbedtls_chacha20_setkey` — Задать ключ шифрования или расшифрования.
- `crypto\mbedtls_chacha20_starts` — Задать nonce и начальное значение счётчика.
- `crypto\mbedtls_chacha20_update` — Зашифровать или расшифровать данные.

### Salsa20 и XSalsa20

Потоковые операции получают байты ключевого потока или применяют их к данным через XOR.

- `crypto\crypto_core_hsalsa20`
- `crypto\crypto_core_hsalsa20_constbytes`
- `crypto\crypto_core_hsalsa20_inputbytes`
- `crypto\crypto_core_hsalsa20_keybytes`
- `crypto\crypto_core_hsalsa20_outputbytes`
- `crypto\crypto_core_salsa20`
- `crypto\crypto_core_salsa2012`
- `crypto\crypto_core_salsa2012_constbytes`
- `crypto\crypto_core_salsa2012_inputbytes`
- `crypto\crypto_core_salsa2012_keybytes`
- `crypto\crypto_core_salsa2012_outputbytes`
- `crypto\crypto_core_salsa208`
- `crypto\crypto_core_salsa208_constbytes`
- `crypto\crypto_core_salsa208_inputbytes`
- `crypto\crypto_core_salsa208_keybytes`
- `crypto\crypto_core_salsa208_outputbytes`
- `crypto\crypto_core_salsa20_constbytes`
- `crypto\crypto_core_salsa20_inputbytes`
- `crypto\crypto_core_salsa20_keybytes`
- `crypto\crypto_core_salsa20_outputbytes`
- `crypto\crypto_stream_salsa20`
- `crypto\crypto_stream_salsa2012`
- `crypto\crypto_stream_salsa2012_keybytes`
- `crypto\crypto_stream_salsa2012_keygen`
- `crypto\crypto_stream_salsa2012_messagebytes_max`
- `crypto\crypto_stream_salsa2012_noncebytes`
- `crypto\crypto_stream_salsa2012_xor`
- `crypto\crypto_stream_salsa208`
- `crypto\crypto_stream_salsa208_keybytes`
- `crypto\crypto_stream_salsa208_keygen`
- `crypto\crypto_stream_salsa208_messagebytes_max`
- `crypto\crypto_stream_salsa208_noncebytes`
- `crypto\crypto_stream_salsa208_xor`
- `crypto\crypto_stream_salsa20_keybytes`
- `crypto\crypto_stream_salsa20_keygen`
- `crypto\crypto_stream_salsa20_messagebytes_max`
- `crypto\crypto_stream_salsa20_noncebytes`
- `crypto\crypto_stream_salsa20_xor`
- `crypto\crypto_stream_salsa20_xor_ic`
- `crypto\crypto_stream_xsalsa20`
- `crypto\crypto_stream_xsalsa20_keybytes`
- `crypto\crypto_stream_xsalsa20_keygen`
- `crypto\crypto_stream_xsalsa20_messagebytes_max`
- `crypto\crypto_stream_xsalsa20_noncebytes`
- `crypto\crypto_stream_xsalsa20_xor`
- `crypto\crypto_stream_xsalsa20_xor_ic`

### Шифрование IP-адресов

Семейство преобразует адреса выбранным ключом; варианты различаются форматом входа и дополнительными параметрами.

- `crypto\crypto_ipcrypt_bytes`
- `crypto\crypto_ipcrypt_decrypt`
- `crypto\crypto_ipcrypt_encrypt`
- `crypto\crypto_ipcrypt_keybytes`
- `crypto\crypto_ipcrypt_keygen`
- `crypto\crypto_ipcrypt_nd_decrypt`
- `crypto\crypto_ipcrypt_nd_encrypt`
- `crypto\crypto_ipcrypt_nd_inputbytes`
- `crypto\crypto_ipcrypt_nd_keybytes`
- `crypto\crypto_ipcrypt_nd_keygen`
- `crypto\crypto_ipcrypt_nd_outputbytes`
- `crypto\crypto_ipcrypt_nd_tweakbytes`
- `crypto\crypto_ipcrypt_ndx_decrypt`
- `crypto\crypto_ipcrypt_ndx_encrypt`
- `crypto\crypto_ipcrypt_ndx_inputbytes`
- `crypto\crypto_ipcrypt_ndx_keybytes`
- `crypto\crypto_ipcrypt_ndx_keygen`
- `crypto\crypto_ipcrypt_ndx_outputbytes`
- `crypto\crypto_ipcrypt_ndx_tweakbytes`
- `crypto\crypto_ipcrypt_pfx_bytes`
- `crypto\crypto_ipcrypt_pfx_decrypt`
- `crypto\crypto_ipcrypt_pfx_encrypt`
- `crypto\crypto_ipcrypt_pfx_keybytes`
- `crypto\crypto_ipcrypt_pfx_keygen`

### Генерация ключевого потока

Функции получают поток байтов или объединяют его с сообщением через XOR.

- `crypto\crypto_stream`
- `crypto\crypto_stream_keybytes`
- `crypto\crypto_stream_keygen`
- `crypto\crypto_stream_messagebytes_max`
- `crypto\crypto_stream_noncebytes`
- `crypto\crypto_stream_primitive`
- `crypto\crypto_stream_xor`

### AES и режимы блочного шифра

Режим задаёт обработку блоков, IV и состояние между частями сообщения.

- `crypto\mbedtls_aes_crypt_cbc` — Зашифровать или расшифровать полные блоки AES-CBC.
- `crypto\mbedtls_aes_crypt_cfb128` — Выполнить шифрование или расшифрование AES-CFB128.
- `crypto\mbedtls_aes_crypt_cfb8` — Выполнить шифрование или расшифрование AES-CFB8.
- `crypto\mbedtls_aes_crypt_ctr` — Выполнить шифрование или расшифрование AES-CTR.
- `crypto\mbedtls_aes_crypt_ecb` — Зашифровать или расшифровать один блок AES.
- `crypto\mbedtls_aes_crypt_ofb` — Выполнить шифрование или расшифрование AES-OFB с обратной связью по выходу.
- `crypto\mbedtls_aes_crypt_xts` — Зашифровать или расшифровать целую единицу данных XTS алгоритмом AES-XTS.
- `crypto\mbedtls_aes_free` — Освободить и очистить заданный контекст AES.
- `crypto\mbedtls_aes_init` — Инициализировать заданный контекст AES.
- `crypto\mbedtls_aes_self_test`
- `crypto\mbedtls_aes_setkey_dec` — Задать ключ расшифрования.
- `crypto\mbedtls_aes_setkey_enc` — Задать ключ шифрования.
- `crypto\mbedtls_aes_xts_free` — Освободить и очистить заданный контекст AES XTS.
- `crypto\mbedtls_aes_xts_init` — Инициализировать заданный контекст AES XTS.
- `crypto\mbedtls_aes_xts_setkey_dec` — Подготовить контекст XTS к расшифрованию и задать ключ.
- `crypto\mbedtls_aes_xts_setkey_enc` — Подготовить контекст XTS к шифрованию и задать ключ.
- `crypto\mbedtls_internal_aes_decrypt` — Расшифровать блок AES.
- `crypto\mbedtls_internal_aes_encrypt` — Зашифровать блок AES.
- `crypto\sodium_runtime_has_aesni`

### ARIA

Контекст хранит ключ ARIA; режим выбирает способ обработки блоков и IV.

- `crypto\mbedtls_aria_crypt_cbc` — Зашифровать или расшифровать полные блоки ARIA-CBC.
- `crypto\mbedtls_aria_crypt_cfb128` — Выполнить шифрование или расшифрование ARIA-CFB128.
- `crypto\mbedtls_aria_crypt_ctr` — Выполнить шифрование или расшифрование ARIA-CTR.
- `crypto\mbedtls_aria_crypt_ecb` — Зашифровать или расшифровать один блок ARIA.
- `crypto\mbedtls_aria_free` — Освободить и очистить заданный контекст ARIA.
- `crypto\mbedtls_aria_init` — Инициализировать заданный контекст ARIA.
- `crypto\mbedtls_aria_self_test`
- `crypto\mbedtls_aria_setkey_dec` — Задать ключ расшифрования.
- `crypto\mbedtls_aria_setkey_enc` — Задать ключ шифрования.
- `crypto\mbedtls_cipher_info_has_variable_iv_size` — Вернуть ненулевое значение, если размер вектора инициализации данного шифра может меняться.
- `crypto\mbedtls_cipher_info_has_variable_key_bitlen` — Вернуть ненулевое значение, если длина ключа данного шифра может меняться.

### Camellia

После задания ключа выбранный режим обрабатывает блоки сообщения.

- `crypto\mbedtls_camellia_crypt_cbc` — Зашифровать или расшифровать буфер в режиме CAMELLIA-CBC.
- `crypto\mbedtls_camellia_crypt_cfb128` — Зашифровать или расшифровать буфер в режиме CAMELLIA-CFB128.
- `crypto\mbedtls_camellia_crypt_ctr` — Зашифровать или расшифровать буфер в режиме CAMELLIA-CTR.
- `crypto\mbedtls_camellia_crypt_ecb` — Зашифровать или расшифровать блок в режиме CAMELLIA-ECB.
- `crypto\mbedtls_camellia_free` — Очистить контекст CAMELLIA.
- `crypto\mbedtls_camellia_init` — Инициализировать контекст CAMELLIA.
- `crypto\mbedtls_camellia_self_test`
- `crypto\mbedtls_camellia_setkey_dec` — Подготовить ключи раундов CAMELLIA для расшифрования.
- `crypto\mbedtls_camellia_setkey_enc` — Подготовить ключи раундов CAMELLIA для шифрования.

### Блочные шифры и общий cipher-контекст

Общий контекст выбирает шифр и его параметры, затем принимает данные и завершает обработку.

- `crypto\mbedtls_cipher_check_tag` — Проверить тег подлинности шифра AEAD.
- `crypto\mbedtls_cipher_crypt` — Зашифровать или расшифровать данные за один вызов для любого шифра, кроме AEAD.
- `crypto\mbedtls_cipher_finish` — Завершить операцию шифра.
- `crypto\mbedtls_cipher_finish_padded` — Завершить операцию шифра.
- `crypto\mbedtls_cipher_free` — Освободить и очистить данные выбранного шифра в `ctx`.
- `crypto\mbedtls_cipher_get_block_size` — Получить размер блока заданного шифра в байтах.
- `crypto\mbedtls_cipher_get_cipher_mode` — Получить режим работы шифра.
- `crypto\mbedtls_cipher_get_iv_size` — Получить размер вектора инициализации или nonce шифра в байтах.
- `crypto\mbedtls_cipher_get_key_bitlen` — Получить длину ключа шифра.
- `crypto\mbedtls_cipher_get_name` — Получить имя заданного шифра строкой.
- `crypto\mbedtls_cipher_get_operation` — Получить выполняемую операцию заданного шифра.
- `crypto\mbedtls_cipher_get_type` — Получить тип заданного шифра.
- `crypto\mbedtls_cipher_info_from_string` — Получить сведения о шифре по его имени.
- `crypto\mbedtls_cipher_info_from_type` — Получить сведения о шифре по его типу.
- `crypto\mbedtls_cipher_info_from_values` — Получить сведения о шифре по его идентификатору, размеру ключа и режиму.
- `crypto\mbedtls_cipher_info_get_block_size` — Получить размер блока в байтах из структуры сведений о шифре.
- `crypto\mbedtls_cipher_info_get_iv_size` — Получить размер вектора инициализации или nonce в байтах из структуры сведений о шифре.
- `crypto\mbedtls_cipher_info_get_key_bitlen` — Получить размер ключа из структуры сведений о шифре.
- `crypto\mbedtls_cipher_info_get_mode` — Получить режим работы из структуры сведений о шифре.
- `crypto\mbedtls_cipher_info_get_name` — Получить понятное человеку название из структуры сведений о шифре.
- `crypto\mbedtls_cipher_info_get_type` — Получить идентификатор из структуры сведений о шифре.
- `crypto\mbedtls_cipher_init` — Инициализировать `ctx` со значением `NONE`.
- `crypto\mbedtls_cipher_list` — Получить список шифров, поддерживаемых общим модулем шифрования.
- `crypto\mbedtls_cipher_reset` — Сбросить состояние шифра.
- `crypto\mbedtls_cipher_set_iv`
- `crypto\mbedtls_cipher_set_padding_mode` — Задать способ заполнения для режимов шифрования, использующих заполнение.
- `crypto\mbedtls_cipher_setkey` — Задать ключ для данного контекста.
- `crypto\mbedtls_cipher_setup` — Подготовить контекст шифра к работе с заданным криптографическим примитивом.
- `crypto\mbedtls_cipher_setup_psa`
- `crypto\mbedtls_cipher_update` — Передать следующую порцию данных шифру.
- `crypto\mbedtls_cipher_update_ad` — Добавить дополнительные данные для шифра AEAD.
- `crypto\mbedtls_cipher_write_tag` — Записать тег подлинности шифра AEAD.
- `crypto\psa_can_do_cipher` — Проверить, готова ли PSA работать с данным шифром.
- `crypto\psa_cipher_abort` — Прервать операцию шифрования.
- `crypto\psa_cipher_decrypt` — Расшифровать сообщение симметричным шифром.
- `crypto\psa_cipher_decrypt_setup` — Задать ключ для поэтапного симметричного расшифрования.
- `crypto\psa_cipher_encrypt` — Зашифровать сообщение симметричным шифром.
- `crypto\psa_cipher_encrypt_setup` — Задать ключ для поэтапного симметричного шифрования.
- `crypto\psa_cipher_finish` — Завершить шифрование или расшифрование сообщения.
- `crypto\psa_cipher_generate_iv` — Сгенерировать вектор инициализации IV для симметричного шифрования.
- `crypto\psa_cipher_operation_init`
- `crypto\psa_cipher_set_iv` — Задать вектор инициализации для симметричного шифрования или расшифрования.
- `crypto\psa_cipher_update` — Зашифровать или расшифровать фрагмент сообщения в активной операции.
- `crypto\apr_crypto_block_cleanup` — Очистить контекст шифрования и расшифрования.
- `crypto\apr_crypto_block_decrypt` — Расшифровать данные из `in` и записать в `out`.
- `crypto\apr_crypto_block_decrypt_finish` — Расшифровать последний блок и записать в `out`.
- `crypto\apr_crypto_block_decrypt_init` — Инициализировать контекст расшифрования произвольных данных заданным ключом.
- `crypto\apr_crypto_block_encrypt` — Зашифровать данные из `in` и записать в `out`.
- `crypto\apr_crypto_block_encrypt_finish` — Зашифровать последний блок и записать в `out`.
- `crypto\apr_crypto_block_encrypt_init` — Инициализировать контекст шифрования произвольных данных заданным ключом.

### DES и Triple DES

Семейство содержит подготовку ключей, проверку их свойств и обработку блоков.

- `crypto\mbedtls_des3_crypt_cbc` — Зашифровать или расшифровать буфер в режиме 3DES-CBC.
- `crypto\mbedtls_des3_crypt_ecb` — Зашифровать или расшифровать блок в режиме 3DES-ECB.
- `crypto\mbedtls_des3_free`
- `crypto\mbedtls_des3_init`
- `crypto\mbedtls_des3_set2key_dec` — Подготовить 112-битные ключи раундов Triple-DES для расшифрования.
- `crypto\mbedtls_des3_set2key_enc` — Подготовить 112-битные ключи раундов Triple-DES для шифрования.
- `crypto\mbedtls_des3_set3key_dec` — Подготовить 168-битные ключи раундов Triple-DES для расшифрования.
- `crypto\mbedtls_des3_set3key_enc` — Подготовить 168-битные ключи раундов Triple-DES для шифрования.
- `crypto\mbedtls_des_crypt_cbc` — Зашифровать или расшифровать буфер в режиме DES-CBC.
- `crypto\mbedtls_des_crypt_ecb` — Зашифровать или расшифровать блок в режиме DES-ECB.
- `crypto\mbedtls_des_free`
- `crypto\mbedtls_des_init`
- `crypto\mbedtls_des_key_check_key_parity` — Проверить нечётный паритет ключа.
- `crypto\mbedtls_des_key_check_weak` — Проверить, что ключ DES не является слабым или полуслабым.
- `crypto\mbedtls_des_key_set_parity` — Установить нечётный паритет заданного ключа.
- `crypto\mbedtls_des_self_test`
- `crypto\mbedtls_des_setkey`
- `crypto\mbedtls_des_setkey_dec` — Подготовить расписание 56-битного ключа DES для расшифрования.
- `crypto\mbedtls_des_setkey_enc` — Подготовить расписание 56-битного ключа DES для шифрования.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `crypto\mbedtls_oid_get_cipher_alg` — Получить `cipher_type` по OID алгоритма шифрования.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
