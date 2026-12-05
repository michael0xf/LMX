# Сертификаты

Сертификаты — библиотека Mbed TLS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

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

| Аргументы | Назначение и применение |
| --- | --- |
| `chain`, `csr`, `ctx` | Целевая цепочка сертификатов/CRL, запрос `csr` или настроенное состояние записи сертификата/`csr`. |
| `buf`, `buflen`, `size` | При parse `buf` содержит входной DER/PEM, `buflen` — его длина; для PEM учитывается завершающий NUL. При write `buf` — выход ёмкостью `size` байт; DER записывается в конец буфера. |
| `path` | Путь файла или каталога, из которого читаются сертификаты. |
| `make_copy`, `cb`, `p_ctx` | Режим копирования DER и callback расширений с пользовательским контекстом. При разборе без копии исходные байты должны жить вместе с разобранным объектом. |
| `f_rng`, `p_rng` | Генератор случайных байт и его состояние для подписи записываемого объекта. |
| `cn`, `dst` | Текст IP-адреса для `parse_cn_inet_pton`; `dst` получает 4 байта IPv4 или 16 байт IPv6 и должен вмещать 16 байт. |

- [`crypto\certificate\mbedtls_x509_crl_parse`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20462) — Разобрать один или несколько CRL и добавить их в связный список.
- [`crypto\certificate\mbedtls_x509_crl_parse_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20476) — Разобрать CRL в формате DER и добавить его в связный список.
- [`crypto\certificate\mbedtls_x509_crl_parse_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20490) — Загрузить один или несколько CRL и добавить их в связный список.
- [`crypto\certificate\mbedtls_x509_crt_parse`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20607) — Разобрать один сертификат DER либо один или несколько объединённых сертификатов PEM и добавить их в связный список.
- [`crypto\certificate\mbedtls_x509_crt_parse_cn_inet_pton`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20621) — Разобрать строку CN как IP-адрес.
- [`crypto\certificate\mbedtls_x509_crt_parse_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20634) — Разобрать один сертификат в формате DER и добавить его в конец заданного связного списка.
- [`crypto\certificate\mbedtls_x509_crt_parse_der_nocopy`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20648) — Разобрать один сертификат в формате DER и добавить его в конец заданного связного списка.
- [`crypto\certificate\mbedtls_x509_crt_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20662) — Разобрать один сертификат в формате DER и добавить его в конец заданного связного списка.
- [`crypto\certificate\mbedtls_x509_crt_parse_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20679) — Загрузить один или несколько сертификатов и добавить их в связный список.
- [`crypto\certificate\mbedtls_x509_crt_parse_path`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20692) — Загрузить файлы сертификатов из заданного каталога и добавить их в связный список.
- [`crypto\certificate\mbedtls_x509_csr_parse`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20859) — Загрузить запрос на подпись сертификата (CSR) в формате DER или PEM.
- [`crypto\certificate\mbedtls_x509_csr_parse_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20873) — Загрузить запрос на подпись сертификата (CSR) в формате DER.
- [`crypto\certificate\mbedtls_x509_csr_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20887) — Загрузить запрос на подпись сертификата (CSR) в формате DER.
- [`crypto\certificate\mbedtls_x509_csr_parse_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20903) — Загрузить запрос на подпись сертификата (CSR).
- [`crypto\certificate\mbedtls_x509write_crt_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21044) — Записать подготовленный сертификат в структуру X509 DER.
- [`crypto\certificate\mbedtls_x509write_crt_pem`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21084) — Записать подготовленный сертификат в строку X509 PEM.
- [`crypto\certificate\mbedtls_x509write_csr_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21326) — Записать запрос на подпись сертификата (CSR) в структуру DER.
- [`crypto\certificate\mbedtls_x509write_csr_pem`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21366) — Записать запрос на подпись сертификата (CSR) в строку PEM.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`san_buf` содержит одно закодированное Subject Alternative Name; `san` принимает разобранное значение.

- [`crypto\certificate\mbedtls_x509_parse_subject_alt_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20954) — Разобрать элемент расширения `SubjectAlternativeNames`.

<a id="purpose-verification"></a>
## Проверка цепочки и подписи

Проверка сопоставляет подписи, ограничения сертификатов и выбранные доверенные корни.

| Аргументы | Назначение и применение |
| --- | --- |
| `crt`, `trust_ca`, `ca_crl`, `crl` | Проверяемая цепочка, доверенные CA и списки отзыва; `crl_init/free` создают/освобождают содержимое объекта `crl`. |
| `cn`, `profile`, `usage`, `usage_oid`, `usage_len` | Ожидаемое имя, профиль разрешённых алгоритмов, флаги использования ключа или OID назначения с длиной в байтах. |
| `flags` | Выходные флаги причин отказа у verify; входные флаги для их форматирования в `verify_info`. |
| `f_vrfy`, `p_vrfy`, `f_ca_cb`, `p_ca_cb`, `rs_ctx` | Callback проверки и поиска доверенных CA с их контекстами; `rs_ctx` сохраняет состояние возобновляемой проверки. |
| `buf`, `size`, `prefix` | Выходное описание `crl`/результата проверки, ёмкость в байтах и префикс каждой строки. |

- [`crypto\certificate\mbedtls_x509_crl_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20423) — Освободить все данные CRL.
- [`crypto\certificate\mbedtls_x509_crl_info`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20435) — Получить строку со сведениями о CRL.
- [`crypto\certificate\mbedtls_x509_crl_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20450) — Инициализировать список или цепочку списков отозванных сертификатов (CRL).
- [`crypto\certificate\mbedtls_x509_crt_check_extended_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20503) — Проверить назначение сертификата по `extendedKeyUsage`.
- [`crypto\certificate\mbedtls_x509_crt_check_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20517) — Проверить назначение сертификата по расширению `keyUsage`.
- [`crypto\certificate\mbedtls_x509_crt_is_revoked`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20594) — Проверить, отозван ли сертификат.
- [`crypto\certificate\mbedtls_x509_crt_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20729) — Проверить цепочку сертификатов.
- [`crypto\certificate\mbedtls_x509_crt_verify_info`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20747) — Получить строку с результатами проверки сертификата.
- [`crypto\certificate\mbedtls_x509_crt_verify_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20762) — Проверить сертификат с возможностью приостановить и возобновить проверку.
- [`crypto\certificate\mbedtls_x509_crt_verify_with_ca_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20782) — Выполнить `mbedtls_x509_crt_verify_with_profile()`, получив список доверенных сертификатов CA через callback.
- [`crypto\certificate\mbedtls_x509_crt_verify_with_profile`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20801) — Проверить цепочку сертификатов по заданному профилю безопасности.

<a id="purpose-writing"></a>
## Создание и запись сертификатов

Заполняют поля и расширения, задают ключ подписи, затем получают выходной PEM или DER.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`csr` — разобранный certificate request; `ctx` — writer сертификата или request. Free освобождает ресурсы объекта своего типа.

- [`crypto\certificate\mbedtls_x509_csr_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20820) — Освободить все данные CSR.
- [`crypto\certificate\mbedtls_x509write_crt_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21060) — Освободить содержимое контекста записи сертификата CRT.
- [`crypto\certificate\mbedtls_x509write_csr_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21342) — Освободить содержимое контекста запроса CSR.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `csr` | Разобранный `csr`, сведения о котором выводятся. |
| `buf`, `size`, `prefix` | Выходной текст, ёмкость буфера в байтах и префикс каждой строки. |

- [`crypto\certificate\mbedtls_x509_csr_info`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20832) — Получить строку со сведениями о CSR.

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`csr` или `ctx` указывает на выделенное место для request/parser/writer; init подготавливает соответствующий объект.

- [`crypto\certificate\mbedtls_x509_csr_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20847)
- [`crypto\certificate\mbedtls_x509write_crt_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21072) — Инициализировать контекст записи сертификата CRT.
- [`crypto\certificate\mbedtls_x509write_csr_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21354) — Инициализировать контекст CSR.

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Настраиваемый объект записи сертификата или CSR. |
| `key`, `md_alg` | Ключ и алгоритм хеша подписи. `set_issuer_key` задаёт ключ подписи издателя, `set_subject_key` — открытый ключ субъекта; CSR использует ключ заявителя. |
| `oid`, `oid_len`, `val`, `val_len`, `critical`, `exts` | `oid` расширения и его DER-значение с длинами в байтах, признак `critical`; `exts` — последовательность `oid` расширенного использования ключа. |
| `is_ca`, `max_pathlen`, `key_usage`, `ns_cert_type` | Признак CA, максимальная длина цепочки подчинённых CA и битовые флаги назначения ключа/сертификата. |
| `serial`, `serial_len` | Серийный номер как MPI либо массив big-endian байтов; `serial_len` — длина массива. |
| `not_before`, `not_after` | Границы срока действия в UTC, строки формата `YYYYMMDDhhmmss`. |

- [`crypto\certificate\mbedtls_x509write_crt_set_authority_key_identifier`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21100) — Задать расширение `authorityKeyIdentifier` сертификата CRT после вызова `mbedtls_x509write_crt_set_issuer_key()`.
- [`crypto\certificate\mbedtls_x509write_crt_set_basic_constraints`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21112) — Задать расширение `basicConstraints` сертификата CRT.
- [`crypto\certificate\mbedtls_x509write_crt_set_ext_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21126) — Задать расширение `Extended Key Usage`, например `MBEDTLS_OID_SERVER_AUTH`.
- [`crypto\certificate\mbedtls_x509write_crt_set_extension`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21139) — Добавить или заменить расширение сертификата CRT.
- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21156)
- [`crypto\certificate\mbedtls_x509write_crt_set_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21182) — Задать флаги расширения `Key Usage`, например `MBEDTLS_X509_KU_DIGITAL_SIGNATURE \| MBEDTLS_X509_KU_KEY_CERT_SIGN`.
- [`crypto\certificate\mbedtls_x509write_crt_set_md_alg`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21195) — Задать хеш-алгоритм для подписи, например `MBEDTLS_MD_SHA1`.
- [`crypto\certificate\mbedtls_x509write_crt_set_ns_cert_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21208) — Задать флаги `Netscape Cert Type`, например `MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT \| MBEDTLS_X509_NS_CERT_TYPE_EMAIL`.
- [`crypto\certificate\mbedtls_x509write_crt_set_serial`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21221)
- [`crypto\certificate\mbedtls_x509write_crt_set_serial_raw`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21234) — Задать серийный номер сертификата.
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21261) — Задать открытый ключ субъекта сертификата.
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key_identifier`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21274) — Задать расширение `subjectKeyIdentifier` сертификата CRT после вызова `mbedtls_x509write_crt_set_subject_key()`.
- [`crypto\certificate\mbedtls_x509write_crt_set_validity`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21299) — Задать срок действия сертификата строками времени UTC в формате `YYYYMMDDhhmmss`, например `20131231235959`.
- [`crypto\certificate\mbedtls_x509write_csr_set_extension`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21382) — Добавить или заменить расширение запроса CSR.
- [`crypto\certificate\mbedtls_x509write_csr_set_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21399)
- [`crypto\certificate\mbedtls_x509write_csr_set_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21412) — Задать флаги расширения `Key Usage`, например `MBEDTLS_X509_KU_DIGITAL_SIGNATURE \| MBEDTLS_X509_KU_KEY_CERT_SIGN`.
- [`crypto\certificate\mbedtls_x509write_csr_set_md_alg`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21425) — Задать хеш-алгоритм для подписи, например `MBEDTLS_MD_SHA1`.
- [`crypto\certificate\mbedtls_x509write_csr_set_ns_cert_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21438) — Задать флаги `Netscape Cert Type`, например `MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT \| MBEDTLS_X509_NS_CERT_TYPE_EMAIL`.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Объект записи сертификата/CSR, в который заносятся поля. |
| `issuer_name`, `subject_name` | Имя издателя/субъекта в виде строки атрибутов DN, например `CN=example,O=Example`. |
| `san_list` | Список альтернативных имён субъекта для расширения SAN. |
| `version` | Код версии `MBEDTLS_X509_CRT_VERSION_*`. |

- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21169) — Задать имя издателя сертификата списком типов OID и значений через запятую, например `C=UK,O=ARM,CN=Mbed TLS CA`.
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_alternative_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21248) — Задать `Subject Alternative Name`.
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21286) — Задать имя субъекта сертификата списком типов OID и значений через запятую, например `C=UK,O=ARM,CN=Mbed TLS Server 1`.
- [`crypto\certificate\mbedtls_x509write_crt_set_version`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21313) — Задать версию сертификата.
- [`crypto\certificate\mbedtls_x509write_csr_set_subject_alternative_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21451) — Задать `Subject Alternative Name`.
- [`crypto\certificate\mbedtls_x509write_csr_set_subject_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21464) — Задать имя субъекта CSR списком типов OID и значений через запятую, например `C=UK,O=ARM,CN=Mbed TLS Server 1`.

<a id="purpose-properties"></a>
## Поля, расширения и ресурсы

Запросы читают поля сертификата; подготовка и освобождение управляют временем жизни его контекста.

| Аргументы | Назначение и применение |
| --- | --- |
| `crt`, `ctx`, `ext_type` | Сертификат или состояние возобновляемой проверки; `ext_type` — битовая маска проверяемых расширений. |
| `buf`, `size`, `prefix` | Выходное текстовое представление, ёмкость в байтах и префикс строк. |
| `dn`, `serial`, `san` | Узел `dn`, серийный номер или разобранное `san`. `dn_get_next` переходит к следующему RDN, `free_subject_alt_name` освобождает `san`. |
| `head`, `name` | Выходной список имён и входная строка `dn` для `string_to_names`. |
| `t1`, `t2`, `from`, `to` | Календарные значения для сравнения; `from/to` сравниваются с текущим системным временем в проверках будущего/прошлого. |
| `tt`, `now` | Входное время `mbedtls_time_t` и выходные календарные поля UTC. |

- [`crypto\certificate\mbedtls_x509_crt_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20530) — Освободить все данные сертификата.
- [`crypto\certificate\mbedtls_x509_crt_get_ca_istrue`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20542) — Прочитать поле `ca_istrue`.
- [`crypto\certificate\mbedtls_x509_crt_has_ext_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20554) — Проверить наличие расширения заданного типа в сертификате.
- [`crypto\certificate\mbedtls_x509_crt_info`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20567) — Получить строку со сведениями о сертификате.
- [`crypto\certificate\mbedtls_x509_crt_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20582) — Инициализировать сертификат или цепочку сертификатов.
- [`crypto\certificate\mbedtls_x509_crt_restart_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20705) — Освободить компоненты контекста возобновления.
- [`crypto\certificate\mbedtls_x509_crt_restart_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20717) — Инициализировать контекст возобновления операции.
- [`crypto\certificate\mbedtls_x509_dn_get_next`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20916) — Получить следующее относительное DN в имени X509.
- [`crypto\certificate\mbedtls_x509_dn_gets`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20928) — Записать текстовое представление DN сертификата в `buf`, не более `size` символов.
- [`crypto\certificate\mbedtls_x509_free_subject_alt_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20942) — Освободить все данные альтернативного имени субъекта сертификата.
- [`crypto\certificate\mbedtls_x509_serial_gets`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20967) — Записать текстовое представление серийного номера сертификата в `buf`, не более `size` символов.
- [`crypto\certificate\mbedtls_x509_string_to_names`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20981) — Преобразовать строку DN сертификата в связный список `mbedtls_x509_name`.
- [`crypto\certificate\mbedtls_x509_time_cmp`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20994) — Сравнить два значения `mbedtls_x509_time`.
- [`crypto\certificate\mbedtls_x509_time_gmtime`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21007) — Заполнить `mbedtls_x509_time` по значению `mbedtls_time_t`.
- [`crypto\certificate\mbedtls_x509_time_is_future`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21020) — Проверить, находится ли `mbedtls_x509_time` в будущем относительно системного времени.
- [`crypto\certificate\mbedtls_x509_time_is_past`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21032) — Проверить, находится ли `mbedtls_x509_time` в прошлом относительно системного времени.

[Все группы операторов](../operators.ru.md)
