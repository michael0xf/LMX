# Кодирование и разбор

Кодирование и разбор — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Каталог](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Каталог](../../docs/core_catalog/catalog/base_mbedtls.lmx) |

<a id="purpose-encoding"></a>
## Кодирование и разбор

- [`crypto\mbedtls_asn1_find_named_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L395) — Найти элемент `named_data` в последовательности или списке по OID.
- [`crypto\mbedtls_asn1_free_named_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L396)
- [`crypto\mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L397) — Освободить все элементы списка `mbedtls_asn1_named_data`.
- [`crypto\mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L398) — Освободить элементы списка `mbedtls_asn1_named_data`, сохранив объекты по внутренним указателям.
- [`crypto\mbedtls_asn1_get_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L399) — Прочитать последовательность ASN.1 `AlgorithmIdentifier`.
- [`crypto\mbedtls_asn1_get_alg_null`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L400) — Прочитать последовательность ASN.1 `AlgorithmIdentifier` с параметрами `NULL` или без параметров.
- [`crypto\mbedtls_asn1_get_bitstring`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L401) — Прочитать тег битовой строки ASN.1 и её значение.
- [`crypto\mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L402) — Прочитать тег битовой строки ASN.1 без неиспользуемых битов и её значение.
- [`crypto\mbedtls_asn1_get_bool`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L403) — Прочитать логический тег ASN.1 и его значение.
- [`crypto\mbedtls_asn1_get_enum`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L404) — Прочитать тег перечисления ASN.1 и его значение.
- [`crypto\mbedtls_asn1_get_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L405) — Прочитать целочисленный тег ASN.1 и его значение.
- [`crypto\mbedtls_asn1_get_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L406) — Получить длину элемента ASN.1.
- [`crypto\mbedtls_asn1_get_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L407) — Прочитать целочисленный тег ASN.1 и его значение.
- [`crypto\mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L408) — Разобрать ASN.1 `SEQUENCE OF <tag>` на элементы.
- [`crypto\mbedtls_asn1_get_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L409) — Получить тег и длину элемента.
- [`crypto\mbedtls_asn1_sequence_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L410) — Освободить связный список последовательности ASN.1, включая первый элемент.
- [`crypto\mbedtls_asn1_store_named_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L411) — Создать или найти элемент `named_data` по OID для записи в последовательность или список.
- [`crypto\mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L412) — Обойти контейнер ASN.1 `SEQUENCE`, вызывая callback для каждого элемента.
- [`crypto\mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L413) — Записать последовательность `AlgorithmIdentifier` в формате ASN.1.
- [`crypto\mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L414) — Записать последовательность `AlgorithmIdentifier` в формате ASN.1.
- [`crypto\mbedtls_asn1_write_bitstring`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L415) — Записать тег битовой строки `MBEDTLS_ASN1_BIT_STRING` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_bool`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L416) — Записать логический тег `MBEDTLS_ASN1_BOOLEAN` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_enum`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L417) — Записать тег перечисления `MBEDTLS_ASN1_ENUMERATED` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L418) — Записать строку в формате ASN.1 с тегом `IA5String` (`MBEDTLS_ASN1_IA5_STRING`).
- [`crypto\mbedtls_asn1_write_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L419) — Записать целочисленный тег `MBEDTLS_ASN1_INTEGER` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L420) — Записать поле длины в формате ASN.1.
- [`crypto\mbedtls_asn1_write_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L421) — Записать число произвольной точности с тегом `MBEDTLS_ASN1_INTEGER` в формате ASN.1.
- [`crypto\mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L422) — Записать тег именованной битовой строки `MBEDTLS_ASN1_BIT_STRING` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_null`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L423) — Записать тег `NULL` (`MBEDTLS_ASN1_NULL`) без данных в формате ASN.1.
- [`crypto\mbedtls_asn1_write_octet_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L424) — Записать тег строки октетов `MBEDTLS_ASN1_OCTET_STRING` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_oid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L425) — Записать тег OID (`MBEDTLS_ASN1_OID`) и данные в формате ASN.1.
- [`crypto\mbedtls_asn1_write_printable_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L426) — Записать строку в формате ASN.1 с тегом `PrintableString` (`MBEDTLS_ASN1_PRINTABLE_STRING`).
- [`crypto\mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L427) — Записать необработанные данные буфера.
- [`crypto\mbedtls_asn1_write_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L428) — Записать тег ASN.1 в формате ASN.1.
- [`crypto\mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L429) — Записать строку в формате ASN.1 с заданным тегом кодировки.
- [`crypto\mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L430) — Записать строку UTF-8 в формате ASN.1 с тегом `UTF8String` (`MBEDTLS_ASN1_UTF8_STRING`).
- [`crypto\mbedtls_base64_decode`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L431) — Декодировать буфер Base64.
- [`crypto\mbedtls_base64_encode`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L432) — Закодировать буфер в Base64.
- [`crypto\mbedtls_base64_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L433)
- [`crypto\mbedtls_oid_from_numeric_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L852) — Закодировать строку ASN.1 OID с десятичными числами через точку: например, `1.2.840.113549` в `\x2A\x86\x48\x86\xF7\x0D`.
- [`crypto\mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L853) — Получить короткое имя по OID атрибута X.509, например `CN` для X520 Common Name.
- [`crypto\mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L854) — Получить описание по OID политики сертификата.
- [`crypto\mbedtls_oid_get_ec_grp`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L856) — Преобразовать OID `NamedCurve` в идентификатор группы EC.
- [`crypto\mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L857) — Преобразовать OID `AlgorithmIdentifier` в идентификатор группы EC для кривых, кодируемых непосредственно на этом уровне.
- [`crypto\mbedtls_oid_get_md_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L859) — Получить `md_type` по OID хеш-алгоритма.
- [`crypto\mbedtls_oid_get_numeric_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L861) — Преобразовать ASN.1 OID в числовую строку: например, `\x2A\x86\x48\x86\xF7\x0D` в `1.2.840.113549`.
- [`crypto\mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L862) — Преобразовать идентификатор группы EC в OID `NamedCurve`.
- [`crypto\mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L863) — Преобразовать идентификатор группы EC в OID `AlgorithmIdentifier` для кривых, кодируемых непосредственно на этом уровне.
- [`crypto\mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L864) — Получить OID хеш-алгоритма по `md_type`.
- [`crypto\mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L865) — Получить OID `PublicKeyAlgorithm` по `pk_type`.
- [`crypto\mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L866) — Получить OID `SignatureAlgorithm` по `md_type` и `pk_type`.
- [`crypto\mbedtls_oid_get_pk_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L867) — Получить `pk_type` по OID `PublicKeyAlgorithm`.
- [`crypto\mbedtls_oid_get_sig_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L869) — Получить `md_type` и `pk_type` по OID `SignatureAlgorithm`.
- [`crypto\mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L870) — Получить описание по OID `SignatureAlgorithm`.
- [`crypto\mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L871) — Преобразовать OID расширения X.509 в локальные значения.
- [`crypto\mbedtls_pem_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L872) — Освободить память контекста PEM.
- [`crypto\mbedtls_pem_get_buffer`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L873) — Получить указатель на декодированные двоичные данные контекста PEM.
- [`crypto\mbedtls_pem_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L874)
- [`crypto\mbedtls_pem_read_buffer`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L875) — Прочитать данные PEM из буфера и сохранить результат в буферах заданного контекста.
- [`crypto\mbedtls_pem_write_buffer`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L876) — Преобразовать буфер DER в буфер PEM.
- [`crypto\sodium_base642bin`](../../docs/core_catalog/catalog/base_libsodium.lmx#L817)
- [`crypto\sodium_base64_encoded_len`](../../docs/core_catalog/catalog/base_libsodium.lmx#L819)
- [`crypto\sodium_bin2base64`](../../docs/core_catalog/catalog/base_libsodium.lmx#L820)
- [`crypto\sodium_bin2hex`](../../docs/core_catalog/catalog/base_libsodium.lmx#L821)
- [`crypto\sodium_bin2ip`](../../docs/core_catalog/catalog/base_libsodium.lmx#L822)
- [`crypto\sodium_hex2bin`](../../docs/core_catalog/catalog/base_libsodium.lmx#L825)
- [`crypto\sodium_ip2bin`](../../docs/core_catalog/catalog/base_libsodium.lmx#L828)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
