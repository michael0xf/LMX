# Защищённые соединения TLS

Защищённые соединения TLS — библиотека Mbed TLS.

[Все группы операторов](../operators.ru.md)

Группа: `net\tls`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |

## Содержание

- [Контексты, протоколы и настройки](#purpose-configuration)
- [Сертификаты и проверка узла](#purpose-identity)
- [Установление защищённого соединения](#purpose-handshake)
- [Сессии и возобновление](#purpose-sessions)
- [Защищённая передача данных](#purpose-io)

<a id="purpose-configuration"></a>
## Контексты, протоколы и настройки

- [`net\tls\mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1078)
- [`net\tls\mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1079)
- [`net\tls\mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1081)
- [`net\tls\mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1082)
- [`net\tls\mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1084) — Задать поддерживаемые протоколы прикладного уровня.
- [`net\tls\mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1085)
- [`net\tls\mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1087) — Задать callback доверенных сертификатов.
- [`net\tls\mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1088) — Задать данные для проверки сертификата другой стороны.
- [`net\tls\mbedtls_ssl_conf_cid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1092) — Задать длину идентификаторов соединения во входящих зашифрованных записях DTLS и поведение при неожиданном CID.
- [`net\tls\mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1093) — Задать допустимые наборы шифров и порядок предпочтения.
- [`net\tls\mbedtls_ssl_conf_curves`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1094)
- [`net\tls\mbedtls_ssl_conf_dbg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1095) — Задать отладочный callback.
- [`net\tls\mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1096) — Задать открытые параметры Диффи — Хеллмана P и G из двоичного представления big-endian. По умолчанию `MBEDTLS_DHM_RFC3526_MODP_2048_[PG]_BIN`.
- [`net\tls\mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1097) — Задать открытые параметры Диффи — Хеллмана P и G из существующего контекста; только на сервере.
- [`net\tls\mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1098) — Задать минимальную длину параметров Диффи — Хеллмана на клиенте; по умолчанию 1024 бита.
- [`net\tls\mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1099) — Задать подсказки DN, отправляемые клиенту в `CertificateRequest`.
- [`net\tls\mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1100) — Включить или выключить защиту DTLS от повторного воспроизведения; на TLS не влияет.
- [`net\tls\mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1101) — Задать предел числа записей с неверным MAC до завершения соединения; только DTLS, на TLS не влияет.
- [`net\tls\mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1102) — Зарегистрировать callback cookie для сервера DTLS.
- [`net\tls\mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1103)
- [`net\tls\mbedtls_ssl_conf_early_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1104) — Задать режим ранних данных.
- [`net\tls\mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1106) — Задать текущий тип конечной точки.
- [`net\tls\mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1107) — Включить или выключить согласование Extended Master Secret; по умолчанию `MBEDTLS_SSL_EXTENDED_MS_ENABLED`.
- [`net\tls\mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1108) — Получить конфигурацию, заданную `mbedtls_ssl_conf_async_private_cb()`.
- [`net\tls\mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1109) — Получить текущий тип конечной точки.
- [`net\tls\mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1110) — Получить пользовательские данные конфигурации SSL как целое.
- [`net\tls\mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1111) — Получить пользовательские данные конфигурации SSL как указатель.
- [`net\tls\mbedtls_ssl_conf_groups`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1112)
- [`net\tls\mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1115) — Задать максимальное число байтов данных 0-RTT.
- [`net\tls\mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1116) — Задать максимальную длину исходящего или согласуемого фрагмента. Обычно это минимум `MBEDTLS_SSL_IN_CONTENT_LEN` и `MBEDTLS_SSL_OUT_CONTENT_LEN`, часто `2^14` байтов. Сервер задаёт предел отправки, клиент также согласует его при установлении соединения. По умолчанию `MBEDTLS_SSL_MAX_FRAG_LEN_NONE`.
- [`net\tls\mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1117) — Задать максимальную поддерживаемую версию, отправляемую клиентом или принимаемую сервером.
- [`net\tls\mbedtls_ssl_conf_max_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1118)
- [`net\tls\mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1119) — Задать минимальную поддерживаемую версию, отправляемую клиентом или принимаемую сервером.
- [`net\tls\mbedtls_ssl_conf_min_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1120)
- [`net\tls\mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1123) — Выбрать порядок наборов шифров по второму параметру модуля SSL-сервера `MBEDTLS_SSL_SRV_C`. По умолчанию `MBEDTLS_SSL_SRV_CIPHERSUITE_ORDER_SERVER`.
- [`net\tls\mbedtls_ssl_conf_rng`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1131) — Задать callback генератора случайных чисел.
- [`net\tls\mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1135) — Сохранить целое число в пользовательских данных конфигурации SSL.
- [`net\tls\mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1136) — Сохранить указатель в пользовательских данных конфигурации SSL.
- [`net\tls\mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1137) — Настроить допустимые алгоритмы подписи для обмена ключами TLS.
- [`net\tls\mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1138)
- [`net\tls\mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1140) — Настроить поддержку идентификатора главного ключа `mki` в расширении `use_srtp`.
- [`net\tls\mbedtls_ssl_conf_transport`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1143) — Задать тип транспорта: TLS или DTLS.
- [`net\tls\mbedtls_ssl_config_defaults`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1145) — Загрузить настройки SSL по умолчанию; предварительно требуется `mbedtls_ssl_config_init()`.
- [`net\tls\mbedtls_ssl_config_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1146) — Освободить контекст конфигурации SSL.
- [`net\tls\mbedtls_ssl_config_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1147) — Инициализировать контекст конфигурации SSL для `mbedtls_ssl_config_defaults()` или `mbedtls_ssl_config_free()`.
- [`net\tls\mbedtls_ssl_context_get_config`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1148) — Получить структуру конфигурации SSL, связанную с SSL-контекстом.
- [`net\tls\mbedtls_ssl_context_load`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1149) — Загрузить сериализованные данные соединения в SSL-контекст.
- [`net\tls\mbedtls_ssl_context_save`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1150) — Сериализовать действующее соединение в буфер.
- [`net\tls\mbedtls_ssl_cookie_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1152)
- [`net\tls\mbedtls_ssl_cookie_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1153)
- [`net\tls\mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1154) — Задать срок действия cookie; по умолчанию `MBEDTLS_SSL_COOKIE_TIMEOUT`.
- [`net\tls\mbedtls_ssl_cookie_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1155) — Подготовить контекст cookie и сгенерировать ключи.
- [`net\tls\mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1157) — Задать `mki_value` текущей сессии DTLS-SRTP.
- [`net\tls\mbedtls_ssl_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1160) — Освободить объекты, на которые ссылается SSL-контекст, и очистить память.
- [`net\tls\mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1161) — Получить имя согласованного протокола прикладного уровня.
- [`net\tls\mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1162) — Получить пользовательский контекст асинхронной операции.
- [`net\tls\mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1163) — Получить число байтов прикладных данных, оставшихся для чтения в текущей записи.
- [`net\tls\mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1164) — Получить имя текущего набора шифров.
- [`net\tls\mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1165) — Получить идентификатор набора шифров по имени.
- [`net\tls\mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1166) — Получить идентификатор текущего набора шифров.
- [`net\tls\mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1167) — Получить имя набора шифров по идентификатору.
- [`net\tls\mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1169) — Получить состояние согласования ранних данных.
- [`net\tls\mbedtls_ssl_get_own_cid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1174) — Получить сведения о нашем запросе использования расширения CID в текущем соединении.
- [`net\tls\mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1179)
- [`net\tls\mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1181) — Получить пользовательские данные SSL-контекста как целое.
- [`net\tls\mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1182) — Получить пользовательские данные SSL-контекста как указатель.
- [`net\tls\mbedtls_ssl_get_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1184) — Получить текущую версию TLS.
- [`net\tls\mbedtls_ssl_get_version_number`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1185) — Получить версию протокола TLS или DTLS, согласованную в соединении.
- [`net\tls\mbedtls_ssl_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1189) — Инициализировать SSL-контекст для `mbedtls_ssl_setup()` или `mbedtls_ssl_free()`.
- [`net\tls\mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1191)
- [`net\tls\mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1207) — Получить пользовательский контекст асинхронной операции.
- [`net\tls\mbedtls_ssl_set_bio`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1208) — Задать callback BIO для записи, чтения и чтения с тайм-аутом.
- [`net\tls\mbedtls_ssl_set_cid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1209) — Настроить использование расширения Connection ID, CID, в последующих согласованиях.
- [`net\tls\mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1210) — Задать сведения идентификации клиента транспортного уровня; только для сервера DTLS.
- [`net\tls\mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1211) — Разрешить или запретить упаковку нескольких записей согласования в одну датаграмму.
- [`net\tls\mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1215) — Задать данные для проверки сертификата другой стороны в текущем согласовании.
- [`net\tls\mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1216) — Задать подсказки DN, отправляемые клиенту в `CertificateRequest`.
- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1217) — Задать пароль EC J-PAKE для текущего согласования.
- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1218) — Задать непрозрачный пароль EC J-PAKE для текущего согласования.
- [`net\tls\mbedtls_ssl_set_mtu`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1222) — Задать максимальную единицу передачи MTU.
- [`net\tls\mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1224) — Задать callback таймера; для DTLS это обязательно.
- [`net\tls\mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1226) — Сохранить целое число в пользовательских данных контекста SSL.
- [`net\tls\mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1227) — Сохранить указатель в пользовательских данных контекста SSL.
- [`net\tls\mbedtls_ssl_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1229) — Подготовить контекст SSL к использованию.
- [`net\tls\mbedtls_ssl_tls_prf`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1236) — Вывести ключи с помощью TLS-PRF.

<a id="purpose-identity"></a>
## Сертификаты и проверка узла

- [`net\tls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1080)
- [`net\tls\mbedtls_ssl_conf_authmode`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1086) — Задать режим проверки сертификата.
- [`net\tls\mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1089) — Задать серверный callback выбора сертификата.
- [`net\tls\mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1090) — Задать профиль безопасности X.509 для проверки.
- [`net\tls\mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1091) — Задать отправку списка допустимых CA в сообщениях `CertificateRequest`; по умолчанию список отправляется.
- [`net\tls\mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1122)
- [`net\tls\mbedtls_ssl_conf_psk`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1124) — Настроить предварительно согласованные ключи PSK и их идентификаторы для наборов шифров на основе PSK.
- [`net\tls\mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1125) — Задать callback PSK на сервере.
- [`net\tls\mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1126) — Настроить один или несколько непрозрачных предварительно согласованных ключей PSK и их идентификаторы для наборов шифров на основе PSK.
- [`net\tls\mbedtls_ssl_conf_sni`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1139) — Задать необязательный серверный callback расширения TLS `ServerName`.
- [`net\tls\mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1142) — Задать поддерживаемые режимы обмена ключами соединений TLS 1.3.
- [`net\tls\mbedtls_ssl_conf_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1144) — Задать необязательный callback проверки.
- [`net\tls\mbedtls_ssl_export_keying_material`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1158) — Вывести общие симметричные ключи сервера и клиента с помощью TLS-Exporter.
- [`net\tls\mbedtls_ssl_get_hostname`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1170) — Получить имя узла, сверяемое с принятым сертификатом сервера.
- [`net\tls\mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1171) — Получить значение расширения SNI для текущего согласования.
- [`net\tls\mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1175) — Получить сертификат другой стороны текущего соединения.
- [`net\tls\mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1176) — Получить сведения об использовании расширения CID в текущем соединении.
- [`net\tls\mbedtls_ssl_get_verify_result`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1183) — Получить результат проверки сертификата.
- [`net\tls\mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1212) — Настроить callback экспорта ключей; по умолчанию отсутствует.
- [`net\tls\mbedtls_ssl_set_hostname`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1213) — Задать или сбросить имя узла для сверки с принятым сертификатом другой стороны.
- [`net\tls\mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1214) — Задать `authmode` текущего согласования.
- [`net\tls\mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1219)
- [`net\tls\mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1220) — Задать предварительно согласованный ключ PSK для текущего согласования.
- [`net\tls\mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1221) — Задать непрозрачный предварительно согласованный ключ PSK для текущего согласования.
- [`net\tls\mbedtls_ssl_set_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1228) — Задать необязательный callback проверки для конкретного соединения.

<a id="purpose-handshake"></a>
## Установление защищённого соединения

- [`net\tls\mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1113) — Задать тайм-ауты повторной передачи при согласовании DTLS; на TLS не влияет.
- [`net\tls\mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1114) — Разрешить или запретить устаревший протокол повторного согласования; по умолчанию `MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION`.
- [`net\tls\mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1128) — Включить или выключить повторное согласование по инициативе другой стороны; по умолчанию `MBEDTLS_SSL_RENEGOTIATION_DISABLED`.
- [`net\tls\mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1129) — Настроить обязательность повторного согласования; по умолчанию обязательно, `max_records = 16`.
- [`net\tls\mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1130) — Задать порог счётчика записей для периодического повторного согласования; по умолчанию `2^48 - 1`.
- [`net\tls\mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1168) — Получить согласованные параметры DTLS-SRTP: профиль защиты и значение MKI.
- [`net\tls\mbedtls_ssl_handshake`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1186) — Выполнить согласование SSL.
- [`net\tls\mbedtls_ssl_handshake_step`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1187)
- [`net\tls\mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1190) — Проверить завершение согласования SSL-контекста, начатого через `mbedtls_ssl_handshake()`.
- [`net\tls\mbedtls_ssl_renegotiate`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1196) — Начать повторное согласование SSL на действующем соединении.

<a id="purpose-sessions"></a>
## Сессии и возобновление

- [`net\tls\mbedtls_ssl_cache_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1066) — Освободить объекты, на которые ссылается контекст кеша, и очистить память.
- [`net\tls\mbedtls_ssl_cache_get`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1067) — Callback чтения кеша; потокобезопасен при включённом `MBEDTLS_THREADING_C`.
- [`net\tls\mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1069) — Получить тайм-аут кеша.
- [`net\tls\mbedtls_ssl_cache_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1070) — Инициализировать контекст SSL-кеша.
- [`net\tls\mbedtls_ssl_cache_remove`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1071) — Удалить запись кеша по идентификатору сессии; потокобезопасно при включённом `MBEDTLS_THREADING_C`.
- [`net\tls\mbedtls_ssl_cache_set`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1072) — Callback записи кеша; потокобезопасен при включённом `MBEDTLS_THREADING_C`.
- [`net\tls\mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1073) — Задать максимальное число записей кеша; по умолчанию `MBEDTLS_SSL_CACHE_DEFAULT_MAX_ENTRIES`, 50.
- [`net\tls\mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1075) — Задать тайм-аут кеша; по умолчанию `MBEDTLS_SSL_CACHE_DEFAULT_TIMEOUT`, 1 день.
- [`net\tls\mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1121) — Задать число сообщений `NewSessionTicket`, отправляемых сервером после согласования.
- [`net\tls\mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1132) — Задать серверные callback кеша сессий. Без них возобновление сессий доступно только при включённых билетах сессий.
- [`net\tls\mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1133) — Включить или выключить билеты сессии TLS 1.2; только для клиента TLS 1.2.
- [`net\tls\mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1134) — Настроить callback билетов SSL-сессии на сервере; по умолчанию отсутствуют.
- [`net\tls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1141) — Включить или выключить обработку `NewSessionTicket`; только для клиента TLS 1.3.
- [`net\tls\mbedtls_ssl_get_session`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1178) — Экспортировать сессию для последующего возобновления.
- [`net\tls\mbedtls_ssl_session_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1199) — Освободить объекты SSL-сессии, включая сертификат другой стороны, и очистить память.
- [`net\tls\mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1200)
- [`net\tls\mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1201) — Получить размер идентификатора сессии.
- [`net\tls\mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1202) — Получить время создания билета сессии.
- [`net\tls\mbedtls_ssl_session_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1203) — Инициализировать структуру SSL-сессии.
- [`net\tls\mbedtls_ssl_session_load`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1204) — Загрузить сериализованные данные сессии в структуру сессии.
- [`net\tls\mbedtls_ssl_session_reset`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1205) — Сбросить инициализированный SSL-контекст для повторного использования, сохранив заданные приложением переменные, указатели функций и данные.
- [`net\tls\mbedtls_ssl_session_save`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1206) — Сериализовать структуру сессии в буфер.
- [`net\tls\mbedtls_ssl_set_session`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1223) — Загрузить сессию для возобновления.
- [`net\tls\mbedtls_ssl_ticket_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1230) — Освободить содержимое контекста и обнулить его.
- [`net\tls\mbedtls_ssl_ticket_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1231) — Инициализировать контекст билетов для `mbedtls_ssl_ticket_setup()` или `mbedtls_ssl_ticket_free()`.
- [`net\tls\mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1233) — Сменить ключ шифрования билетов сессии на указанный новый ключ.
- [`net\tls\mbedtls_ssl_ticket_setup`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1234) — Подготовить контекст к непосредственному использованию.

<a id="purpose-io"></a>
## Защищённая передача данных

- [`net\tls\mbedtls_ssl_check_pending`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1076) — Проверить наличие данных, уже прочитанных из транспорта, но ещё не обработанных.
- [`net\tls\mbedtls_ssl_check_record`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1077) — Проверить, содержит ли буфер корректную подлинную запись, которая ещё не встречалась; только DTLS.
- [`net\tls\mbedtls_ssl_close_notify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1083) — Уведомить другую сторону о закрытии соединения.
- [`net\tls\mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1105) — Включить или выключить Encrypt-then-MAC; по умолчанию `MBEDTLS_SSL_ETM_ENABLED`.
- [`net\tls\mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1127) — Задать тайм-аут `mbedtls_ssl_read()`. По умолчанию время ожидания не ограничено.
- [`net\tls\mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1172) — Получить текущий максимальный размер полезных данных входящей записи в байтах.
- [`net\tls\mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1173) — Получить текущий максимальный размер полезных данных исходящей записи в байтах.
- [`net\tls\mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1177) — Получить максимальное число байтов, добавляемых записью.
- [`net\tls\mbedtls_ssl_read`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1192) — Прочитать не более `len` байтов прикладных данных.
- [`net\tls\mbedtls_ssl_read_early_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1193) — Прочитать не более `len` байтов ранних данных.
- [`net\tls\mbedtls_ssl_send_alert_message`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1197) — Отправить сообщение предупреждения.
- [`net\tls\mbedtls_ssl_write`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1237) — Попытаться записать ровно `len` байтов данных приложения.
- [`net\tls\mbedtls_ssl_write_early_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1238) — Попытаться записать ровно `len` байтов ранних данных приложения во время согласования соединения.

[Все группы операторов](../operators.ru.md)
