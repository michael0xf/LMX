# Кодирование и разбор

Кодирование и разбор — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Группа: `crypto`.

Эти методы преобразуют представление ключей и двоичных данных: ASN.1 задаёт структуру, PEM добавляет текстовую оболочку, Base64 и hex кодируют байты. При декодировании проверяют длину результата и ошибку разбора.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_libsodium.lm3) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

<a id="purpose-encoding"></a>
## Кодирование и разбор

### Разбор ASN.1

Разбор читает тег и длину, затем значение соответствующего элемента.

- `crypto\mbedtls_asn1_find_named_data` — Найти элемент `named_data` в последовательности или списке по OID.
- `crypto\mbedtls_asn1_free_named_data`
- `crypto\mbedtls_asn1_free_named_data_list` — Освободить все элементы списка `mbedtls_asn1_named_data`.
- `crypto\mbedtls_asn1_free_named_data_list_shallow` — Освободить элементы списка `mbedtls_asn1_named_data`, сохранив объекты по внутренним указателям.
- `crypto\mbedtls_asn1_get_alg` — Прочитать последовательность ASN.1 `AlgorithmIdentifier`.
- `crypto\mbedtls_asn1_get_alg_null` — Прочитать последовательность ASN.1 `AlgorithmIdentifier` с параметрами `NULL` или без параметров.
- `crypto\mbedtls_asn1_get_bitstring` — Прочитать тег битовой строки ASN.1 и её значение.
- `crypto\mbedtls_asn1_get_bitstring_null` — Прочитать тег битовой строки ASN.1 без неиспользуемых битов и её значение.
- `crypto\mbedtls_asn1_get_bool` — Прочитать логический тег ASN.1 и его значение.
- `crypto\mbedtls_asn1_get_enum` — Прочитать тег перечисления ASN.1 и его значение.
- `crypto\mbedtls_asn1_get_int` — Прочитать целочисленный тег ASN.1 и его значение.
- `crypto\mbedtls_asn1_get_len` — Получить длину элемента ASN.1.
- `crypto\mbedtls_asn1_get_mpi` — Прочитать целочисленный тег ASN.1 и его значение.
- `crypto\mbedtls_asn1_get_sequence_of` — Разобрать ASN.1 `SEQUENCE OF <tag>` на элементы.
- `crypto\mbedtls_asn1_get_tag` — Получить тег и длину элемента.
- `crypto\mbedtls_asn1_sequence_free` — Освободить связный список последовательности ASN.1, включая первый элемент.
- `crypto\mbedtls_asn1_store_named_data` — Создать или найти элемент `named_data` по OID для записи в последовательность или список.
- `crypto\mbedtls_asn1_traverse_sequence_of` — Обойти контейнер ASN.1 `SEQUENCE`, вызывая callback для каждого элемента.

### Запись ASN.1

Запись кодирует значения с их тегами и длинами в выходной буфер.

- `crypto\mbedtls_asn1_write_algorithm_identifier` — Записать последовательность `AlgorithmIdentifier` в формате ASN.1.
- `crypto\mbedtls_asn1_write_algorithm_identifier_ext` — Записать последовательность `AlgorithmIdentifier` в формате ASN.1.
- `crypto\mbedtls_asn1_write_bitstring` — Записать тег битовой строки `MBEDTLS_ASN1_BIT_STRING` и значение в формате ASN.1.
- `crypto\mbedtls_asn1_write_bool` — Записать логический тег `MBEDTLS_ASN1_BOOLEAN` и значение в формате ASN.1.
- `crypto\mbedtls_asn1_write_enum` — Записать тег перечисления `MBEDTLS_ASN1_ENUMERATED` и значение в формате ASN.1.
- `crypto\mbedtls_asn1_write_ia5_string` — Записать строку в формате ASN.1 с тегом `IA5String` (`MBEDTLS_ASN1_IA5_STRING`).
- `crypto\mbedtls_asn1_write_int` — Записать целочисленный тег `MBEDTLS_ASN1_INTEGER` и значение в формате ASN.1.
- `crypto\mbedtls_asn1_write_len` — Записать поле длины в формате ASN.1.
- `crypto\mbedtls_asn1_write_mpi` — Записать число произвольной точности с тегом `MBEDTLS_ASN1_INTEGER` в формате ASN.1.
- `crypto\mbedtls_asn1_write_named_bitstring` — Записать тег именованной битовой строки `MBEDTLS_ASN1_BIT_STRING` и значение в формате ASN.1.
- `crypto\mbedtls_asn1_write_null` — Записать тег `NULL` (`MBEDTLS_ASN1_NULL`) без данных в формате ASN.1.
- `crypto\mbedtls_asn1_write_octet_string` — Записать тег строки октетов `MBEDTLS_ASN1_OCTET_STRING` и значение в формате ASN.1.
- `crypto\mbedtls_asn1_write_oid` — Записать тег OID (`MBEDTLS_ASN1_OID`) и данные в формате ASN.1.
- `crypto\mbedtls_asn1_write_printable_string` — Записать строку в формате ASN.1 с тегом `PrintableString` (`MBEDTLS_ASN1_PRINTABLE_STRING`).
- `crypto\mbedtls_asn1_write_raw_buffer` — Записать необработанные данные буфера.
- `crypto\mbedtls_asn1_write_tag` — Записать тег ASN.1 в формате ASN.1.
- `crypto\mbedtls_asn1_write_tagged_string` — Записать строку в формате ASN.1 с заданным тегом кодировки.
- `crypto\mbedtls_asn1_write_utf8_string` — Записать строку UTF-8 в формате ASN.1 с тегом `UTF8String` (`MBEDTLS_ASN1_UTF8_STRING`).

### Текстовые и двоичные представления

Преобразования меняют представление байтов; выходной буфер должен вмещать закодированное значение.

- `crypto\mbedtls_base64_decode` — Декодировать буфер Base64.
- `crypto\mbedtls_base64_encode` — Закодировать буфер в Base64.
- `crypto\mbedtls_base64_self_test`
- `crypto\mbedtls_oid_from_numeric_string` — Закодировать строку ASN.1 OID с десятичными числами через точку: например, `1.2.840.113549` в `\x2A\x86\x48\x86\xF7\x0D`.
- `crypto\mbedtls_oid_get_attr_short_name` — Получить короткое имя по OID атрибута X.509, например `CN` для X520 Common Name.
- `crypto\mbedtls_oid_get_certificate_policies` — Получить описание по OID политики сертификата.
- `crypto\mbedtls_oid_get_ec_grp` — Преобразовать OID `NamedCurve` в идентификатор группы EC.
- `crypto\mbedtls_oid_get_ec_grp_algid` — Преобразовать OID `AlgorithmIdentifier` в идентификатор группы EC для кривых, кодируемых непосредственно на этом уровне.
- `crypto\mbedtls_oid_get_md_alg` — Получить `md_type` по OID хеш-алгоритма.
- `crypto\mbedtls_oid_get_numeric_string` — Преобразовать ASN.1 OID в числовую строку: например, `\x2A\x86\x48\x86\xF7\x0D` в `1.2.840.113549`.
- `crypto\mbedtls_oid_get_oid_by_ec_grp` — Преобразовать идентификатор группы EC в OID `NamedCurve`.
- `crypto\mbedtls_oid_get_oid_by_ec_grp_algid` — Преобразовать идентификатор группы EC в OID `AlgorithmIdentifier` для кривых, кодируемых непосредственно на этом уровне.
- `crypto\mbedtls_oid_get_oid_by_md` — Получить OID хеш-алгоритма по `md_type`.
- `crypto\mbedtls_oid_get_oid_by_pk_alg` — Получить OID `PublicKeyAlgorithm` по `pk_type`.
- `crypto\mbedtls_oid_get_oid_by_sig_alg` — Получить OID `SignatureAlgorithm` по `md_type` и `pk_type`.
- `crypto\mbedtls_oid_get_pk_alg` — Получить `pk_type` по OID `PublicKeyAlgorithm`.
- `crypto\mbedtls_oid_get_sig_alg` — Получить `md_type` и `pk_type` по OID `SignatureAlgorithm`.
- `crypto\mbedtls_oid_get_sig_alg_desc` — Получить описание по OID `SignatureAlgorithm`.
- `crypto\mbedtls_oid_get_x509_ext_type` — Преобразовать OID расширения X.509 в локальные значения.
- `crypto\mbedtls_pem_free` — Освободить память контекста PEM.
- `crypto\mbedtls_pem_get_buffer` — Получить указатель на декодированные двоичные данные контекста PEM.
- `crypto\mbedtls_pem_init`
- `crypto\mbedtls_pem_read_buffer` — Прочитать данные PEM из буфера и сохранить результат в буферах заданного контекста.
- `crypto\mbedtls_pem_write_buffer` — Преобразовать буфер DER в буфер PEM.
- `crypto\sodium_base642bin`
- `crypto\sodium_base64_encoded_len`
- `crypto\sodium_bin2base64`
- `crypto\sodium_bin2hex`
- `crypto\sodium_bin2ip`
- `crypto\sodium_hex2bin`
- `crypto\sodium_ip2bin`

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
