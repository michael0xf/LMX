# Сертификаты

Сертификаты — библиотека Mbed TLS.

[Все группы операторов](../operators.ru.md)

Группа: `crypto\certificate`.

Сертификат связывает открытый ключ с описанием владельца и подписью выдавшей стороны. Обычная последовательность: разобрать сертификаты, задать доверенные корни и проверить цепочку; создание сертификата использует отдельный контекст записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

## Содержание

- [Чтение и разбор сертификатов](#purpose-parsing)
- [Проверка цепочки и подписи](#purpose-verification)
- [Создание и запись сертификатов](#purpose-writing)
- [Поля, расширения и ресурсы](#purpose-properties)

<a id="purpose-parsing"></a>
## Чтение и разбор сертификатов

Разбор превращает PEM или DER в поля сертификата и связанные записи цепочки.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `crypto\certificate\mbedtls_x509_crl_parse` — Разобрать один или несколько CRL и добавить их в связный список.
- `crypto\certificate\mbedtls_x509_crl_parse_der` — Разобрать CRL в формате DER и добавить его в связный список.
- `crypto\certificate\mbedtls_x509_crl_parse_file` — Загрузить один или несколько CRL и добавить их в связный список.
- `crypto\certificate\mbedtls_x509_crt_parse` — Разобрать один сертификат DER либо один или несколько объединённых сертификатов PEM и добавить их в связный список.
- `crypto\certificate\mbedtls_x509_crt_parse_cn_inet_pton` — Разобрать строку CN как IP-адрес.
- `crypto\certificate\mbedtls_x509_crt_parse_der` — Разобрать один сертификат в формате DER и добавить его в конец заданного связного списка.
- `crypto\certificate\mbedtls_x509_crt_parse_der_nocopy` — Разобрать один сертификат в формате DER и добавить его в конец заданного связного списка.
- `crypto\certificate\mbedtls_x509_crt_parse_der_with_ext_cb` — Разобрать один сертификат в формате DER и добавить его в конец заданного связного списка.
- `crypto\certificate\mbedtls_x509_crt_parse_file` — Загрузить один или несколько сертификатов и добавить их в связный список.
- `crypto\certificate\mbedtls_x509_crt_parse_path` — Загрузить файлы сертификатов из заданного каталога и добавить их в связный список.
- `crypto\certificate\mbedtls_x509_csr_parse` — Загрузить запрос на подпись сертификата (CSR) в формате DER или PEM.
- `crypto\certificate\mbedtls_x509_csr_parse_der` — Загрузить запрос на подпись сертификата (CSR) в формате DER.
- `crypto\certificate\mbedtls_x509_csr_parse_der_with_ext_cb` — Загрузить запрос на подпись сертификата (CSR) в формате DER.
- `crypto\certificate\mbedtls_x509_csr_parse_file` — Загрузить запрос на подпись сертификата (CSR).
- `crypto\certificate\mbedtls_x509write_crt_der` — Записать подготовленный сертификат в структуру X509 DER.
- `crypto\certificate\mbedtls_x509write_crt_pem` — Записать подготовленный сертификат в строку X509 PEM.
- `crypto\certificate\mbedtls_x509write_csr_der` — Записать запрос на подпись сертификата (CSR) в структуру DER.
- `crypto\certificate\mbedtls_x509write_csr_pem` — Записать запрос на подпись сертификата (CSR) в строку PEM.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `crypto\certificate\mbedtls_x509_parse_subject_alt_name` — Разобрать элемент расширения `SubjectAlternativeNames`.

<a id="purpose-verification"></a>
## Проверка цепочки и подписи

Проверка сопоставляет подписи, ограничения сертификатов и выбранные доверенные корни.

- `crypto\certificate\mbedtls_x509_crl_free` — Освободить все данные CRL.
- `crypto\certificate\mbedtls_x509_crl_info` — Получить строку со сведениями о CRL.
- `crypto\certificate\mbedtls_x509_crl_init` — Инициализировать список или цепочку списков отозванных сертификатов (CRL).
- `crypto\certificate\mbedtls_x509_crt_check_extended_key_usage` — Проверить назначение сертификата по `extendedKeyUsage`.
- `crypto\certificate\mbedtls_x509_crt_check_key_usage` — Проверить назначение сертификата по расширению `keyUsage`.
- `crypto\certificate\mbedtls_x509_crt_is_revoked` — Проверить, отозван ли сертификат.
- `crypto\certificate\mbedtls_x509_crt_verify` — Проверить цепочку сертификатов.
- `crypto\certificate\mbedtls_x509_crt_verify_info` — Получить строку с результатами проверки сертификата.
- `crypto\certificate\mbedtls_x509_crt_verify_restartable` — Проверить сертификат с возможностью приостановить и возобновить проверку.
- `crypto\certificate\mbedtls_x509_crt_verify_with_ca_cb` — Выполнить `mbedtls_x509_crt_verify_with_profile()`, получив список доверенных сертификатов CA через callback.
- `crypto\certificate\mbedtls_x509_crt_verify_with_profile` — Проверить цепочку сертификатов по заданному профилю безопасности.

<a id="purpose-writing"></a>
## Создание и запись сертификатов

Заполняют поля и расширения, задают ключ подписи, затем получают выходной PEM или DER.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

- `crypto\certificate\mbedtls_x509_csr_free` — Освободить все данные CSR.
- `crypto\certificate\mbedtls_x509write_crt_free` — Освободить содержимое контекста записи сертификата CRT.
- `crypto\certificate\mbedtls_x509write_csr_free` — Освободить содержимое контекста запроса CSR.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

- `crypto\certificate\mbedtls_x509_csr_info` — Получить строку со сведениями о CSR.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

- `crypto\certificate\mbedtls_x509_csr_init`
- `crypto\certificate\mbedtls_x509write_crt_init` — Инициализировать контекст записи сертификата CRT.
- `crypto\certificate\mbedtls_x509write_csr_init` — Инициализировать контекст CSR.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

- `crypto\certificate\mbedtls_x509write_crt_set_authority_key_identifier` — Задать расширение `authorityKeyIdentifier` сертификата CRT после вызова `mbedtls_x509write_crt_set_issuer_key()`.
- `crypto\certificate\mbedtls_x509write_crt_set_basic_constraints` — Задать расширение `basicConstraints` сертификата CRT.
- `crypto\certificate\mbedtls_x509write_crt_set_ext_key_usage` — Задать расширение `Extended Key Usage`, например `MBEDTLS_OID_SERVER_AUTH`.
- `crypto\certificate\mbedtls_x509write_crt_set_extension` — Добавить или заменить расширение сертификата CRT.
- `crypto\certificate\mbedtls_x509write_crt_set_issuer_key`
- `crypto\certificate\mbedtls_x509write_crt_set_key_usage` — Задать флаги расширения `Key Usage`, например `MBEDTLS_X509_KU_DIGITAL_SIGNATURE \| MBEDTLS_X509_KU_KEY_CERT_SIGN`.
- `crypto\certificate\mbedtls_x509write_crt_set_md_alg` — Задать хеш-алгоритм для подписи, например `MBEDTLS_MD_SHA1`.
- `crypto\certificate\mbedtls_x509write_crt_set_ns_cert_type` — Задать флаги `Netscape Cert Type`, например `MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT \| MBEDTLS_X509_NS_CERT_TYPE_EMAIL`.
- `crypto\certificate\mbedtls_x509write_crt_set_serial`
- `crypto\certificate\mbedtls_x509write_crt_set_serial_raw` — Задать серийный номер сертификата.
- `crypto\certificate\mbedtls_x509write_crt_set_subject_key` — Задать открытый ключ субъекта сертификата.
- `crypto\certificate\mbedtls_x509write_crt_set_subject_key_identifier` — Задать расширение `subjectKeyIdentifier` сертификата CRT после вызова `mbedtls_x509write_crt_set_subject_key()`.
- `crypto\certificate\mbedtls_x509write_crt_set_validity` — Задать срок действия сертификата строками времени UTC в формате `YYYYMMDDhhmmss`, например `20131231235959`.
- `crypto\certificate\mbedtls_x509write_csr_set_extension` — Добавить или заменить расширение запроса CSR.
- `crypto\certificate\mbedtls_x509write_csr_set_key`
- `crypto\certificate\mbedtls_x509write_csr_set_key_usage` — Задать флаги расширения `Key Usage`, например `MBEDTLS_X509_KU_DIGITAL_SIGNATURE \| MBEDTLS_X509_KU_KEY_CERT_SIGN`.
- `crypto\certificate\mbedtls_x509write_csr_set_md_alg` — Задать хеш-алгоритм для подписи, например `MBEDTLS_MD_SHA1`.
- `crypto\certificate\mbedtls_x509write_csr_set_ns_cert_type` — Задать флаги `Netscape Cert Type`, например `MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT \| MBEDTLS_X509_NS_CERT_TYPE_EMAIL`.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

- `crypto\certificate\mbedtls_x509write_crt_set_issuer_name` — Задать имя издателя сертификата списком типов OID и значений через запятую, например `C=UK,O=ARM,CN=Mbed TLS CA`.
- `crypto\certificate\mbedtls_x509write_crt_set_subject_alternative_name` — Задать `Subject Alternative Name`.
- `crypto\certificate\mbedtls_x509write_crt_set_subject_name` — Задать имя субъекта сертификата списком типов OID и значений через запятую, например `C=UK,O=ARM,CN=Mbed TLS Server 1`.
- `crypto\certificate\mbedtls_x509write_crt_set_version` — Задать версию сертификата.
- `crypto\certificate\mbedtls_x509write_csr_set_subject_alternative_name` — Задать `Subject Alternative Name`.
- `crypto\certificate\mbedtls_x509write_csr_set_subject_name` — Задать имя субъекта CSR списком типов OID и значений через запятую, например `C=UK,O=ARM,CN=Mbed TLS Server 1`.

<a id="purpose-properties"></a>
## Поля, расширения и ресурсы

Запросы читают поля сертификата; подготовка и освобождение управляют временем жизни его контекста.

- `crypto\certificate\mbedtls_x509_crt_free` — Освободить все данные сертификата.
- `crypto\certificate\mbedtls_x509_crt_get_ca_istrue` — Прочитать поле `ca_istrue`.
- `crypto\certificate\mbedtls_x509_crt_has_ext_type` — Проверить наличие расширения заданного типа в сертификате.
- `crypto\certificate\mbedtls_x509_crt_info` — Получить строку со сведениями о сертификате.
- `crypto\certificate\mbedtls_x509_crt_init` — Инициализировать сертификат или цепочку сертификатов.
- `crypto\certificate\mbedtls_x509_crt_restart_free` — Освободить компоненты контекста возобновления.
- `crypto\certificate\mbedtls_x509_crt_restart_init` — Инициализировать контекст возобновления операции.
- `crypto\certificate\mbedtls_x509_dn_get_next` — Получить следующее относительное DN в имени X509.
- `crypto\certificate\mbedtls_x509_dn_gets` — Записать текстовое представление DN сертификата в `buf`, не более `size` символов.
- `crypto\certificate\mbedtls_x509_free_subject_alt_name` — Освободить все данные альтернативного имени субъекта сертификата.
- `crypto\certificate\mbedtls_x509_serial_gets` — Записать текстовое представление серийного номера сертификата в `buf`, не более `size` символов.
- `crypto\certificate\mbedtls_x509_string_to_names` — Преобразовать строку DN сертификата в связный список `mbedtls_x509_name`.
- `crypto\certificate\mbedtls_x509_time_cmp` — Сравнить два значения `mbedtls_x509_time`.
- `crypto\certificate\mbedtls_x509_time_gmtime` — Заполнить `mbedtls_x509_time` по значению `mbedtls_time_t`.
- `crypto\certificate\mbedtls_x509_time_is_future` — Проверить, находится ли `mbedtls_x509_time` в будущем относительно системного времени.
- `crypto\certificate\mbedtls_x509_time_is_past` — Проверить, находится ли `mbedtls_x509_time` в прошлом относительно системного времени.

[Все группы операторов](../operators.ru.md)
