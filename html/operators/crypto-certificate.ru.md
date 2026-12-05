# Сертификаты

Сертификаты — библиотека Mbed TLS.

[Все группы операторов](../operators.ru.md)

Группа: `crypto\certificate`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |

## Содержание

- [Чтение и разбор сертификатов](#purpose-parsing)
- [Проверка цепочки и подписи](#purpose-verification)
- [Создание и запись сертификатов](#purpose-writing)
- [Поля, расширения и ресурсы](#purpose-properties)

<a id="purpose-parsing"></a>
## Чтение и разбор сертификатов

- [`crypto\certificate\mbedtls_x509_crl_parse`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1259) — Разобрать один или несколько CRL и добавить их в связный список.
- [`crypto\certificate\mbedtls_x509_crl_parse_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1260) — Разобрать CRL в формате DER и добавить его в связный список.
- [`crypto\certificate\mbedtls_x509_crl_parse_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1261) — Загрузить один или несколько CRL и добавить их в связный список.
- [`crypto\certificate\mbedtls_x509_crt_parse`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1272) — Разобрать один сертификат DER либо один или несколько объединённых сертификатов PEM и добавить их в связный список.
- [`crypto\certificate\mbedtls_x509_crt_parse_cn_inet_pton`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1273) — Разобрать строку CN как IP-адрес.
- [`crypto\certificate\mbedtls_x509_crt_parse_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1274) — Разобрать один сертификат в формате DER и добавить его в конец заданного связного списка.
- [`crypto\certificate\mbedtls_x509_crt_parse_der_nocopy`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1275) — Разобрать один сертификат в формате DER и добавить его в конец заданного связного списка.
- [`crypto\certificate\mbedtls_x509_crt_parse_der_with_ext_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1276) — Разобрать один сертификат в формате DER и добавить его в конец заданного связного списка.
- [`crypto\certificate\mbedtls_x509_crt_parse_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1277) — Загрузить один или несколько сертификатов и добавить их в связный список.
- [`crypto\certificate\mbedtls_x509_crt_parse_path`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1278) — Загрузить файлы сертификатов из заданного каталога и добавить их в связный список.
- [`crypto\certificate\mbedtls_x509_csr_parse`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1290) — Загрузить запрос на подпись сертификата (CSR) в формате DER или PEM.
- [`crypto\certificate\mbedtls_x509_csr_parse_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1291) — Загрузить запрос на подпись сертификата (CSR) в формате DER.
- [`crypto\certificate\mbedtls_x509_csr_parse_der_with_ext_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1292) — Загрузить запрос на подпись сертификата (CSR) в формате DER.
- [`crypto\certificate\mbedtls_x509_csr_parse_file`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1293) — Загрузить запрос на подпись сертификата (CSR).
- [`crypto\certificate\mbedtls_x509_parse_subject_alt_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1297) — Разобрать элемент расширения `SubjectAlternativeNames`.
- [`crypto\certificate\mbedtls_x509write_crt_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1304) — Записать подготовленный сертификат в структуру X509 DER.
- [`crypto\certificate\mbedtls_x509write_crt_pem`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1307) — Записать подготовленный сертификат в строку X509 PEM.
- [`crypto\certificate\mbedtls_x509write_csr_der`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1325) — Записать запрос на подпись сертификата (CSR) в структуру DER.
- [`crypto\certificate\mbedtls_x509write_csr_pem`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1328) — Записать запрос на подпись сертификата (CSR) в строку PEM.

<a id="purpose-verification"></a>
## Проверка цепочки и подписи

- [`crypto\certificate\mbedtls_x509_crl_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1256) — Освободить все данные CRL.
- [`crypto\certificate\mbedtls_x509_crl_info`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1257) — Получить строку со сведениями о CRL.
- [`crypto\certificate\mbedtls_x509_crl_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1258) — Инициализировать список или цепочку списков отозванных сертификатов (CRL).
- [`crypto\certificate\mbedtls_x509_crt_check_extended_key_usage`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1263) — Проверить назначение сертификата по `extendedKeyUsage`.
- [`crypto\certificate\mbedtls_x509_crt_check_key_usage`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1264) — Проверить назначение сертификата по расширению `keyUsage`.
- [`crypto\certificate\mbedtls_x509_crt_is_revoked`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1271) — Проверить, отозван ли сертификат.
- [`crypto\certificate\mbedtls_x509_crt_verify`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1281) — Проверить цепочку сертификатов.
- [`crypto\certificate\mbedtls_x509_crt_verify_info`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1282) — Получить строку с результатами проверки сертификата.
- [`crypto\certificate\mbedtls_x509_crt_verify_restartable`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1283) — Проверить сертификат с возможностью приостановить и возобновить проверку.
- [`crypto\certificate\mbedtls_x509_crt_verify_with_ca_cb`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1284) — Выполнить `mbedtls_x509_crt_verify_with_profile()`, получив список доверенных сертификатов CA через callback.
- [`crypto\certificate\mbedtls_x509_crt_verify_with_profile`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1285) — Проверить цепочку сертификатов по заданному профилю безопасности.

<a id="purpose-writing"></a>
## Создание и запись сертификатов

- [`crypto\certificate\mbedtls_x509_csr_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1287) — Освободить все данные CSR.
- [`crypto\certificate\mbedtls_x509_csr_info`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1288) — Получить строку со сведениями о CSR.
- [`crypto\certificate\mbedtls_x509_csr_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1289)
- [`crypto\certificate\mbedtls_x509write_crt_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1305) — Освободить содержимое контекста записи сертификата CRT.
- [`crypto\certificate\mbedtls_x509write_crt_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1306) — Инициализировать контекст записи сертификата CRT.
- [`crypto\certificate\mbedtls_x509write_crt_set_authority_key_identifier`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1308) — Задать расширение `authorityKeyIdentifier` сертификата CRT после вызова `mbedtls_x509write_crt_set_issuer_key()`.
- [`crypto\certificate\mbedtls_x509write_crt_set_basic_constraints`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1309) — Задать расширение `basicConstraints` сертификата CRT.
- [`crypto\certificate\mbedtls_x509write_crt_set_ext_key_usage`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1310) — Задать расширение `Extended Key Usage`, например `MBEDTLS_OID_SERVER_AUTH`.
- [`crypto\certificate\mbedtls_x509write_crt_set_extension`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1311) — Добавить или заменить расширение сертификата CRT.
- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1312)
- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1313) — Задать имя издателя сертификата списком типов OID и значений через запятую, например `C=UK,O=ARM,CN=Mbed TLS CA`.
- [`crypto\certificate\mbedtls_x509write_crt_set_key_usage`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1314) — Задать флаги расширения `Key Usage`, например `MBEDTLS_X509_KU_DIGITAL_SIGNATURE \| MBEDTLS_X509_KU_KEY_CERT_SIGN`.
- [`crypto\certificate\mbedtls_x509write_crt_set_md_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1315) — Задать хеш-алгоритм для подписи, например `MBEDTLS_MD_SHA1`.
- [`crypto\certificate\mbedtls_x509write_crt_set_ns_cert_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1316) — Задать флаги `Netscape Cert Type`, например `MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT \| MBEDTLS_X509_NS_CERT_TYPE_EMAIL`.
- [`crypto\certificate\mbedtls_x509write_crt_set_serial`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1317)
- [`crypto\certificate\mbedtls_x509write_crt_set_serial_raw`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1318) — Задать серийный номер сертификата.
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_alternative_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1319) — Задать `Subject Alternative Name`.
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1320) — Задать открытый ключ субъекта сертификата.
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key_identifier`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1321) — Задать расширение `subjectKeyIdentifier` сертификата CRT после вызова `mbedtls_x509write_crt_set_subject_key()`.
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1322) — Задать имя субъекта сертификата списком типов OID и значений через запятую, например `C=UK,O=ARM,CN=Mbed TLS Server 1`.
- [`crypto\certificate\mbedtls_x509write_crt_set_validity`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1323) — Задать срок действия сертификата строками времени UTC в формате `YYYYMMDDhhmmss`, например `20131231235959`.
- [`crypto\certificate\mbedtls_x509write_crt_set_version`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1324) — Задать версию сертификата.
- [`crypto\certificate\mbedtls_x509write_csr_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1326) — Освободить содержимое контекста запроса CSR.
- [`crypto\certificate\mbedtls_x509write_csr_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1327) — Инициализировать контекст CSR.
- [`crypto\certificate\mbedtls_x509write_csr_set_extension`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1329) — Добавить или заменить расширение запроса CSR.
- [`crypto\certificate\mbedtls_x509write_csr_set_key`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1330)
- [`crypto\certificate\mbedtls_x509write_csr_set_key_usage`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1331) — Задать флаги расширения `Key Usage`, например `MBEDTLS_X509_KU_DIGITAL_SIGNATURE \| MBEDTLS_X509_KU_KEY_CERT_SIGN`.
- [`crypto\certificate\mbedtls_x509write_csr_set_md_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1332) — Задать хеш-алгоритм для подписи, например `MBEDTLS_MD_SHA1`.
- [`crypto\certificate\mbedtls_x509write_csr_set_ns_cert_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1333) — Задать флаги `Netscape Cert Type`, например `MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT \| MBEDTLS_X509_NS_CERT_TYPE_EMAIL`.
- [`crypto\certificate\mbedtls_x509write_csr_set_subject_alternative_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1334) — Задать `Subject Alternative Name`.
- [`crypto\certificate\mbedtls_x509write_csr_set_subject_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1335) — Задать имя субъекта CSR списком типов OID и значений через запятую, например `C=UK,O=ARM,CN=Mbed TLS Server 1`.

<a id="purpose-properties"></a>
## Поля, расширения и ресурсы

- [`crypto\certificate\mbedtls_x509_crt_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1266) — Освободить все данные сертификата.
- [`crypto\certificate\mbedtls_x509_crt_get_ca_istrue`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1267) — Прочитать поле `ca_istrue`.
- [`crypto\certificate\mbedtls_x509_crt_has_ext_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1268) — Проверить наличие расширения заданного типа в сертификате.
- [`crypto\certificate\mbedtls_x509_crt_info`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1269) — Получить строку со сведениями о сертификате.
- [`crypto\certificate\mbedtls_x509_crt_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1270) — Инициализировать сертификат или цепочку сертификатов.
- [`crypto\certificate\mbedtls_x509_crt_restart_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1279) — Освободить компоненты контекста возобновления.
- [`crypto\certificate\mbedtls_x509_crt_restart_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1280) — Инициализировать контекст возобновления операции.
- [`crypto\certificate\mbedtls_x509_dn_get_next`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1294) — Получить следующее относительное DN в имени X509.
- [`crypto\certificate\mbedtls_x509_dn_gets`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1295) — Записать текстовое представление DN сертификата в `buf`, не более `size` символов.
- [`crypto\certificate\mbedtls_x509_free_subject_alt_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1296) — Освободить все данные альтернативного имени субъекта сертификата.
- [`crypto\certificate\mbedtls_x509_serial_gets`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1298) — Записать текстовое представление серийного номера сертификата в `buf`, не более `size` символов.
- [`crypto\certificate\mbedtls_x509_string_to_names`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1299) — Преобразовать строку DN сертификата в связный список `mbedtls_x509_name`.
- [`crypto\certificate\mbedtls_x509_time_cmp`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1300) — Сравнить два значения `mbedtls_x509_time`.
- [`crypto\certificate\mbedtls_x509_time_gmtime`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1301) — Заполнить `mbedtls_x509_time` по значению `mbedtls_time_t`.
- [`crypto\certificate\mbedtls_x509_time_is_future`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1302) — Проверить, находится ли `mbedtls_x509_time` в будущем относительно системного времени.
- [`crypto\certificate\mbedtls_x509_time_is_past`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L1303) — Проверить, находится ли `mbedtls_x509_time` в прошлом относительно системного времени.

[Все группы операторов](../operators.ru.md)
