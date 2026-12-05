# monocypher

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

<a id="library-systems-monocypher"></a>
## monocypher

Криптографические операции, включая сравнение аутентификаторов фиксированного размера за постоянное время.

[Справка библиотеки](../../docs/core_catalog/bindings/systems_monocypher.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/systems_monocypher.lm3) · [Каталог операций](../../docs/core_catalog/catalog/systems_monocypher.lmx)

### Пример

Сравнение двух 16-байтовых значений с различием в одном байте и проверка результата -1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_monocypher\capi_4413cc7f1b85b981(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | A readable 16-byte all-zero array. |
| `arg_b` | A readable 16-byte array whose first byte is 1 and whose remaining bytes are zero. |

Условия примера:

- Both regions contain at least 16 readable bytes; no C-string terminator semantics apply.
- Both inputs are borrowed read-only; the comparison retains no pointer.

В проверке примера ожидается: `-1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/systems_monocypher.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `monocypher/src/monocypher.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_aead_init_djb`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L105) | `void crypto_aead_init_djb ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] )` |
| [`crypto\crypto_aead_init_ietf`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L107) | `void crypto_aead_init_ietf ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] )` |
| [`crypto\crypto_aead_init_x`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L103) | `void crypto_aead_init_x ( crypto_aead_ctx * ctx , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] )` |
| [`crypto\crypto_aead_lock`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L82) | `void crypto_aead_lock ( uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )` |
| [`crypto\crypto_aead_read`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L115) | `int crypto_aead_read ( crypto_aead_ctx * ctx , uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )` |
| [`crypto\crypto_aead_unlock`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L88) | `int crypto_aead_unlock ( uint8_t * plain_text , const uint8_t mac [ 16 ] , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , const uint8_t * ad , size_t ad_size , const uint8_t * cipher_text , size_t text_size )` |
| [`crypto\crypto_aead_write`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L110) | `void crypto_aead_write ( crypto_aead_ctx * ctx , uint8_t * cipher_text , uint8_t mac [ 16 ] , const uint8_t * ad , size_t ad_size , const uint8_t * plain_text , size_t text_size )` |
| [`crypto\crypto_argon2`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L181) | `void crypto_argon2 ( uint8_t * hash , uint32_t hash_size , void * work_area , crypto_argon2_config config , crypto_argon2_inputs inputs , crypto_argon2_extras extras )` |
| [`crypto\crypto_blake2b`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L126) | `void crypto_blake2b ( uint8_t * hash , size_t hash_size , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_blake2b_final`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L149) | `void crypto_blake2b_final ( crypto_blake2b_ctx * ctx , uint8_t * hash )` |
| [`crypto\crypto_blake2b_init`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L144) | `void crypto_blake2b_init ( crypto_blake2b_ctx * ctx , size_t hash_size )` |
| [`crypto\crypto_blake2b_keyed`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L129) | `void crypto_blake2b_keyed ( uint8_t * hash , size_t hash_size , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_blake2b_keyed_init`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L145) | `void crypto_blake2b_keyed_init ( crypto_blake2b_ctx * ctx , size_t hash_size , const uint8_t * key , size_t key_size )` |
| [`crypto\crypto_blake2b_update`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L147) | `void crypto_blake2b_update ( crypto_blake2b_ctx * ctx , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_chacha20_djb`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L256) | `uint64_t crypto_chacha20_djb ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 8 ] , uint64_t ctr )` |
| [`crypto\crypto_chacha20_h`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L250) | `void crypto_chacha20_h ( uint8_t out [ 32 ] , const uint8_t key [ 32 ] , const uint8_t in [ 16 ] )` |
| [`crypto\crypto_chacha20_ietf`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L262) | `uint32_t crypto_chacha20_ietf ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 12 ] , uint32_t ctr )` |
| [`crypto\crypto_chacha20_x`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L268) | `uint64_t crypto_chacha20_x ( uint8_t * cipher_text , const uint8_t * plain_text , size_t text_size , const uint8_t key [ 32 ] , const uint8_t nonce [ 24 ] , uint64_t ctr )` |
| [`crypto\crypto_eddsa_check`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L225) | `int crypto_eddsa_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_eddsa_check_equation`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L240) | `int crypto_eddsa_check_equation ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t h_ram [ 32 ] )` |
| [`crypto\crypto_eddsa_key_pair`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L219) | `void crypto_eddsa_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )` |
| [`crypto\crypto_eddsa_mul_add`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L235) | `void crypto_eddsa_mul_add ( uint8_t r [ 32 ] , const uint8_t a [ 32 ] , const uint8_t b [ 32 ] , const uint8_t c [ 32 ] )` |
| [`crypto\crypto_eddsa_reduce`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L234) | `void crypto_eddsa_reduce ( uint8_t reduced [ 32 ] , const uint8_t expanded [ 64 ] )` |
| [`crypto\crypto_eddsa_scalarbase`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L239) | `void crypto_eddsa_scalarbase ( uint8_t point [ 32 ] , const uint8_t scalar [ 32 ] )` |
| [`crypto\crypto_eddsa_sign`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L222) | `void crypto_eddsa_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_eddsa_to_x25519`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L230) | `void crypto_eddsa_to_x25519 ( uint8_t x25519 [ 32 ] , const uint8_t eddsa [ 32 ] )` |
| [`crypto\crypto_eddsa_trim_scalar`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L233) | `void crypto_eddsa_trim_scalar ( uint8_t out [ 32 ] , const uint8_t in [ 32 ] )` |
| [`crypto\crypto_elligator_key_pair`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L314) | `void crypto_elligator_key_pair ( uint8_t hidden [ 32 ] , uint8_t secret_key [ 32 ] , uint8_t seed [ 32 ] )` |
| [`crypto\crypto_elligator_map`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L309) | `void crypto_elligator_map ( uint8_t curve [ 32 ] , const uint8_t hidden [ 32 ] )` |
| [`crypto\crypto_elligator_rev`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L310) | `int crypto_elligator_rev ( uint8_t hidden [ 32 ] , const uint8_t curve [ 32 ] , uint8_t tweak )` |
| [`crypto\crypto_poly1305`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L284) | `void crypto_poly1305 ( uint8_t mac [ 16 ] , const uint8_t * message , size_t message_size , const uint8_t key [ 32 ] )` |
| [`crypto\crypto_poly1305_final`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L302) | `void crypto_poly1305_final ( crypto_poly1305_ctx * ctx , uint8_t mac [ 16 ] )` |
| [`crypto\crypto_poly1305_init`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L299) | `void crypto_poly1305_init ( crypto_poly1305_ctx * ctx , const uint8_t key [ 32 ] )` |
| [`crypto\crypto_poly1305_update`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L300) | `void crypto_poly1305_update ( crypto_poly1305_ctx * ctx , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_verify16`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L70) | `int crypto_verify16 ( const uint8_t a [ 16 ] , const uint8_t b [ 16 ] )` |
| [`crypto\crypto_verify32`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L71) | `int crypto_verify32 ( const uint8_t a [ 32 ] , const uint8_t b [ 32 ] )` |
| [`crypto\crypto_verify64`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L72) | `int crypto_verify64 ( const uint8_t a [ 64 ] , const uint8_t b [ 64 ] )` |
| [`crypto\crypto_wipe`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L77) | `void crypto_wipe ( void * secret , size_t size )` |
| [`crypto\crypto_x25519`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L194) | `void crypto_x25519 ( uint8_t raw_shared_secret [ 32 ] , const uint8_t your_secret_key [ 32 ] , const uint8_t their_public_key [ 32 ] )` |
| [`crypto\crypto_x25519_dirty_fast`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L212) | `void crypto_x25519_dirty_fast ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )` |
| [`crypto\crypto_x25519_dirty_small`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L211) | `void crypto_x25519_dirty_small ( uint8_t pk [ 32 ] , const uint8_t sk [ 32 ] )` |
| [`crypto\crypto_x25519_inverse`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L204) | `void crypto_x25519_inverse ( uint8_t blind_salt [ 32 ] , const uint8_t private_key [ 32 ] , const uint8_t curve_point [ 32 ] )` |
| [`crypto\crypto_x25519_public_key`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L192) | `void crypto_x25519_public_key ( uint8_t public_key [ 32 ] , const uint8_t secret_key [ 32 ] )` |
| [`crypto\crypto_x25519_to_eddsa`](../../third_party/lmx_c99_compact/vendor/monocypher/src/monocypher.h#L199) | `void crypto_x25519_to_eddsa ( uint8_t eddsa [ 32 ] , const uint8_t x25519 [ 32 ] )` |

#### `monocypher/src/optional/monocypher-ed25519.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\crypto_ed25519_check`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L124) | `int crypto_ed25519_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_ed25519_key_pair`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L118) | `void crypto_ed25519_key_pair ( uint8_t secret_key [ 64 ] , uint8_t public_key [ 32 ] , uint8_t seed [ 32 ] )` |
| [`crypto\crypto_ed25519_ph_check`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L132) | `int crypto_ed25519_ph_check ( const uint8_t signature [ 64 ] , const uint8_t public_key [ 32 ] , const uint8_t message_hash [ 64 ] )` |
| [`crypto\crypto_ed25519_ph_sign`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L129) | `void crypto_ed25519_ph_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t message_hash [ 64 ] )` |
| [`crypto\crypto_ed25519_sign`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L121) | `void crypto_ed25519_sign ( uint8_t signature [ 64 ] , const uint8_t secret_key [ 64 ] , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_sha512`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L90) | `void crypto_sha512 ( uint8_t hash [ 64 ] , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_sha512_final`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L89) | `void crypto_sha512_final ( crypto_sha512_ctx * ctx , uint8_t hash [ 64 ] )` |
| [`crypto\crypto_sha512_hkdf`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L109) | `void crypto_sha512_hkdf ( uint8_t * okm , size_t okm_size , const uint8_t * ikm , size_t ikm_size , const uint8_t * salt , size_t salt_size , const uint8_t * info , size_t info_size )` |
| [`crypto\crypto_sha512_hkdf_expand`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L106) | `void crypto_sha512_hkdf_expand ( uint8_t * okm , size_t okm_size , const uint8_t * prk , size_t prk_size , const uint8_t * info , size_t info_size )` |
| [`crypto\crypto_sha512_hmac`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L100) | `void crypto_sha512_hmac ( uint8_t hmac [ 64 ] , const uint8_t * key , size_t key_size , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_sha512_hmac_final`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L99) | `void crypto_sha512_hmac_final ( crypto_sha512_hmac_ctx * ctx , uint8_t hmac [ 64 ] )` |
| [`crypto\crypto_sha512_hmac_init`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L95) | `void crypto_sha512_hmac_init ( crypto_sha512_hmac_ctx * ctx , const uint8_t * key , size_t key_size )` |
| [`crypto\crypto_sha512_hmac_update`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L97) | `void crypto_sha512_hmac_update ( crypto_sha512_hmac_ctx * ctx , const uint8_t * message , size_t message_size )` |
| [`crypto\crypto_sha512_init`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L86) | `void crypto_sha512_init ( crypto_sha512_ctx * ctx )` |
| [`crypto\crypto_sha512_update`](../../third_party/lmx_c99_compact/vendor/monocypher/src/optional/monocypher-ed25519.h#L87) | `void crypto_sha512_update ( crypto_sha512_ctx * ctx , const uint8_t * message , size_t message_size )` |

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
