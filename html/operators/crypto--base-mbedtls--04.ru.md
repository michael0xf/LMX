# Mbed TLS — psa/crypto_extra.h … psa/crypto_values.h

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

<a id="library-base-mbedtls"></a>
## Mbed TLS

TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. Запрос версии не требует сети или ключей.

[Справка библиотеки](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/base_mbedtls.lm3) · [Каталог операций](../../docs/core_catalog/catalog/base_mbedtls.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `psa/crypto_extra.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_psa_crypto_free`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L242) | `void mbedtls_psa_crypto_free ( void )` |
| [`crypto\mbedtls_psa_external_get_random`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L500) | External random generator function, implemented by the platform. `psa_status_t mbedtls_psa_external_get_random ( mbedtls_psa_external_random_context_t * context , uint8_t * output , size_t output_size , size_t * output_length )` |
| [`crypto\mbedtls_psa_get_stats`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L281) | Get statistics about resource consumption related to the PSA keystore. `void mbedtls_psa_get_stats ( mbedtls_psa_stats_t * stats )` |
| [`crypto\mbedtls_psa_inject_entropy`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L352) | Inject an initial entropy seed for the random generator into secure storage. `psa_status_t mbedtls_psa_inject_entropy ( const uint8_t * seed , size_t seed_size )` |
| [`crypto\mbedtls_psa_platform_get_builtin_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L746) | Platform function to obtain the location and slot number of a built-in key. `psa_status_t mbedtls_psa_platform_get_builtin_key ( mbedtls_svc_key_id_t key_id , psa_key_lifetime_t * lifetime , psa_drv_slot_number_t * slot_number )` |
| [`crypto\mbedtls_psa_register_se_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L225) | Register a key that is already present in a secure element. `psa_status_t mbedtls_psa_register_se_key ( const psa_key_attributes_t * attributes )` |
| [`crypto\psa_can_do_cipher`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L795) | Tell if PSA is ready for this cipher. `int psa_can_do_cipher ( psa_key_type_t key_type , psa_algorithm_t cipher_alg )` |
| [`crypto\psa_can_do_hash`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L780) | Check if PSA is capable of handling the specified hash algorithm. `int psa_can_do_hash ( psa_algorithm_t hash_alg )` |
| [`crypto\psa_clear_key_slot_number`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L171) | Remove the slot number attribute from a key attribute structure. `static inline void psa_clear_key_slot_number ( psa_key_attributes_t * attributes )` |
| [`crypto\psa_crypto_driver_pake_get_cipher_suite`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1607) | Get the cipher suite from given inputs. `psa_status_t psa_crypto_driver_pake_get_cipher_suite ( const psa_crypto_driver_pake_inputs_t * inputs , psa_pake_cipher_suite_t * cipher_suite )` |
| [`crypto\psa_crypto_driver_pake_get_password`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1529) | Get the password from given inputs. `psa_status_t psa_crypto_driver_pake_get_password ( const psa_crypto_driver_pake_inputs_t * inputs , uint8_t * buffer , size_t buffer_size , size_t * buffer_length )` |
| [`crypto\psa_crypto_driver_pake_get_password_len`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1513) | Get the length of the password in bytes from given inputs. `psa_status_t psa_crypto_driver_pake_get_password_len ( const psa_crypto_driver_pake_inputs_t * inputs , size_t * password_len )` |
| [`crypto\psa_crypto_driver_pake_get_peer`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1593) | Get the peer id from given inputs. `psa_status_t psa_crypto_driver_pake_get_peer ( const psa_crypto_driver_pake_inputs_t * inputs , uint8_t * peer_id , size_t peer_id_size , size_t * peer_id_length )` |
| [`crypto\psa_crypto_driver_pake_get_peer_len`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1557) | Get the length of the peer id in bytes from given inputs. `psa_status_t psa_crypto_driver_pake_get_peer_len ( const psa_crypto_driver_pake_inputs_t * inputs , size_t * peer_len )` |
| [`crypto\psa_crypto_driver_pake_get_user`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1575) | Get the user id from given inputs. `psa_status_t psa_crypto_driver_pake_get_user ( const psa_crypto_driver_pake_inputs_t * inputs , uint8_t * user_id , size_t user_id_size , size_t * user_id_len )` |
| [`crypto\psa_crypto_driver_pake_get_user_len`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1543) | Get the length of the user id in bytes from given inputs. `psa_status_t psa_crypto_driver_pake_get_user_len ( const psa_crypto_driver_pake_inputs_t * inputs , size_t * user_len )` |
| [`crypto\psa_get_key_enrollment_algorithm`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L100) | Retrieve the enrollment algorithm policy from key attributes. `static inline psa_algorithm_t psa_get_key_enrollment_algorithm ( const psa_key_attributes_t * attributes )` |
| [`crypto\psa_get_key_slot_number`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L130) | Retrieve the slot number where a key is stored. `psa_status_t psa_get_key_slot_number ( const psa_key_attributes_t * attributes , psa_key_slot_number_t * slot_number )` |
| [`crypto\psa_key_id_is_builtin`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L696) | Test whether a key identifier belongs to the builtin key range. `static inline int psa_key_id_is_builtin ( psa_key_id_t key_id )` |
| [`crypto\psa_pake_abort`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L2064) | Abort a PAKE operation. `psa_status_t psa_pake_abort ( psa_pake_operation_t * operation )` |
| [`crypto\psa_pake_cipher_suite_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1362) | `static psa_pake_cipher_suite_t psa_pake_cipher_suite_init ( void )` |
| [`crypto\psa_pake_cs_get_algorithm`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1370) | Retrieve the PAKE algorithm from a PAKE cipher suite. `static psa_algorithm_t psa_pake_cs_get_algorithm ( const psa_pake_cipher_suite_t * cipher_suite )` |
| [`crypto\psa_pake_cs_get_bits`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1430) | Retrieve the PAKE primitive bit-size from a PAKE cipher suite. `static uint16_t psa_pake_cs_get_bits ( const psa_pake_cipher_suite_t * cipher_suite )` |
| [`crypto\psa_pake_cs_get_family`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1421) | Retrieve the PAKE family from a PAKE cipher suite. `static psa_pake_family_t psa_pake_cs_get_family ( const psa_pake_cipher_suite_t * cipher_suite )` |
| [`crypto\psa_pake_cs_get_hash`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1441) | Retrieve the hash algorithm from a PAKE cipher suite. `static psa_algorithm_t psa_pake_cs_get_hash ( const psa_pake_cipher_suite_t * cipher_suite )` |
| [`crypto\psa_pake_cs_get_primitive`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1396) | Retrieve the primitive from a PAKE cipher suite. `static psa_pake_primitive_t psa_pake_cs_get_primitive ( const psa_pake_cipher_suite_t * cipher_suite )` |
| [`crypto\psa_pake_cs_set_algorithm`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1387) | Declare the PAKE algorithm for the cipher suite. `static void psa_pake_cs_set_algorithm ( psa_pake_cipher_suite_t * cipher_suite , psa_algorithm_t algorithm )` |
| [`crypto\psa_pake_cs_set_hash`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1460) | Declare the hash algorithm for a PAKE cipher suite. `static void psa_pake_cs_set_hash ( psa_pake_cipher_suite_t * cipher_suite , psa_algorithm_t hash )` |
| [`crypto\psa_pake_cs_set_primitive`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1412) | Declare the primitive for a PAKE cipher suite. `static void psa_pake_cs_set_primitive ( psa_pake_cipher_suite_t * cipher_suite , psa_pake_primitive_t primitive )` |
| [`crypto\psa_pake_get_implicit_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L2037) | Get implicitly confirmed shared secret from a PAKE. `psa_status_t psa_pake_get_implicit_key ( psa_pake_operation_t * operation , psa_key_derivation_operation_t * output )` |
| [`crypto\psa_pake_input`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1974) | Provide input for a step of a password-authenticated key exchange. `psa_status_t psa_pake_input ( psa_pake_operation_t * operation , psa_pake_step_t step , const uint8_t * input , size_t input_length )` |
| [`crypto\psa_pake_operation_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1501) | `static psa_pake_operation_t psa_pake_operation_init ( void )` |
| [`crypto\psa_pake_output`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1919) | Get output for a step of a password-authenticated key exchange. `psa_status_t psa_pake_output ( psa_pake_operation_t * operation , psa_pake_step_t step , uint8_t * output , size_t output_size , size_t * output_length )` |
| [`crypto\psa_pake_set_password_key`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1729) | Set the password for a password-authenticated key exchange from key ID. `psa_status_t psa_pake_set_password_key ( psa_pake_operation_t * operation , mbedtls_svc_key_id_t password )` |
| [`crypto\psa_pake_set_peer`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1819) | Set the peer ID for a password-authenticated key exchange. `psa_status_t psa_pake_set_peer ( psa_pake_operation_t * operation , const uint8_t * peer_id , size_t peer_id_len )` |
| [`crypto\psa_pake_set_role`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1861) | Set the application role for a password-authenticated key exchange. `psa_status_t psa_pake_set_role ( psa_pake_operation_t * operation , psa_pake_role_t role )` |
| [`crypto\psa_pake_set_user`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1773) | Set the user ID for a password-authenticated key exchange. `psa_status_t psa_pake_set_user ( psa_pake_operation_t * operation , const uint8_t * user_id , size_t user_id_len )` |
| [`crypto\psa_pake_setup`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1681) | Set the session information for a password-authenticated key exchange. `psa_status_t psa_pake_setup ( psa_pake_operation_t * operation , const psa_pake_cipher_suite_t * cipher_suite )` |
| [`crypto\psa_random_deplete`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L607) | Force a reseed of the PSA random generator the next time it is used. `psa_status_t psa_random_deplete ( void )` |
| [`crypto\psa_random_reseed`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L575) | `psa_status_t psa_random_reseed ( const uint8_t * perso , size_t perso_size )` |
| [`crypto\psa_random_set_prediction_resistance`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L652) | Enable or disable prediction resistance in the PSA random generator. `psa_status_t psa_random_set_prediction_resistance ( unsigned enabled )` |
| [`crypto\psa_set_key_enrollment_algorithm`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L87) | Declare the enrollment algorithm for a key. `static inline void psa_set_key_enrollment_algorithm ( psa_key_attributes_t * attributes , psa_algorithm_t alg2 )` |
| [`crypto\psa_set_key_slot_number`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L157) | Choose the slot number where a key is stored. `static inline void psa_set_key_slot_number ( psa_key_attributes_t * attributes , psa_key_slot_number_t slot_number )` |

#### `psa/crypto_platform.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_key_owner_id_equal`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_platform.h#L57) | Compare two key owner identifiers. `static inline int mbedtls_key_owner_id_equal ( mbedtls_key_owner_id_t id1 , mbedtls_key_owner_id_t id2 )` |

#### `psa/crypto_se_driver.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\psa_register_se_driver`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_se_driver.h#L1373) | Register an external cryptoprocessor (secure element) driver. `psa_status_t psa_register_se_driver ( psa_key_location_t location , const psa_drv_se_t * methods )` |

#### `psa/crypto_struct.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\psa_extend_key_usage_flags`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L383) | `static inline void psa_extend_key_usage_flags ( psa_key_usage_t * usage_flags )` |
| [`crypto\psa_key_policy_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L276) | `static inline struct psa_key_policy_s psa_key_policy_init ( void )` |
| [`crypto\psa_sign_hash_interruptible_operation_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L477) | `static inline struct psa_sign_hash_interruptible_operation_s psa_sign_hash_interruptible_operation_init ( void )` |
| [`crypto\psa_verify_hash_interruptible_operation_init`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L515) | `static inline struct psa_verify_hash_interruptible_operation_s psa_verify_hash_interruptible_operation_init ( void )` |

#### `psa/crypto_values.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`crypto\mbedtls_svc_key_id_equal`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2461) | Compare two key identifiers. `static inline int mbedtls_svc_key_id_equal ( mbedtls_svc_key_id_t id1 , mbedtls_svc_key_id_t id2 )` |
| [`crypto\mbedtls_svc_key_id_is_null`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2473) | Check whether a key identifier is null. `static inline int mbedtls_svc_key_id_is_null ( mbedtls_svc_key_id_t key )` |
| [`crypto\mbedtls_svc_key_id_make`](../../third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2446) | Utility to initialize a key identifier at runtime. `static inline mbedtls_svc_key_id_t mbedtls_svc_key_id_make ( unsigned int unused , psa_key_id_t key_id )` |

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
