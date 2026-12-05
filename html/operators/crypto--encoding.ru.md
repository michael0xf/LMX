# Кодирование и разбор

Кодирование и разбор — библиотеки libsodium и Mbed TLS.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Эти методы преобразуют представление ключей и двоичных данных: ASN.1 задаёт структуру, PEM добавляет текстовую оболочку, Base64 и hex кодируют байты. При декодировании проверяют длину результата и ошибку разбора.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

<a id="purpose-encoding"></a>
## Кодирование и разбор

### Разбор ASN.1

Разбор читает тег и длину, затем значение соответствующего элемента.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `end` | Текущая позиция разбора и конец входного диапазона. При успехе `*p` сдвигается за разобранную часть. |
| `alg`, `params`, `bs`, `X`, `cur` | Выходные описания алгоритма, его параметров, битовой строки, большого числа или последовательности. |
| `val`, `len` | У `get_*` — выходное значение или длина содержимого; у поиска `len` — длина `oid`, у `store_named_data` `val` — входные байты. |
| `list`, `head`, `entry`, `name`, `seq` | Список или узел ASN.1. `store_named_data` обновляет голову `list`; функции `free_*` освобождают соответствующие узлы. `name` здесь — узел списка, а не строка. |
| `oid`, `oid_len`, `val_len` | Искомый/добавляемый `oid` и его длина; `val_len` задаёт длину сохраняемого значения в байтах. |
| `tag`, `tag_must_mask`, `tag_must_val`, `tag_may_mask`, `tag_may_val` | Ожидаемый тег; маски и значения задают обязательные и допускаемые теги при обходе последовательности. |
| `cb`, `ctx` | Callback для найденных элементов и передаваемые ему пользовательские данные. |

- [`crypto\mbedtls_asn1_find_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L28189) — Найти элемент `named_data` в последовательности или списке по OID.
- [`crypto\mbedtls_asn1_free_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L28190)
- [`crypto\mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/bindings/crypto.lm2#L28191) — Освободить все элементы списка `mbedtls_asn1_named_data`.
- [`crypto\mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/bindings/crypto.lm2#L28192) — Освободить элементы списка `mbedtls_asn1_named_data`, сохранив объекты по внутренним указателям.
- [`crypto\mbedtls_asn1_get_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28193) — Прочитать последовательность ASN.1 `AlgorithmIdentifier`.
- [`crypto\mbedtls_asn1_get_alg_null`](../../docs/core_catalog/bindings/crypto.lm2#L28194) — Прочитать последовательность ASN.1 `AlgorithmIdentifier` с параметрами `NULL` или без параметров.
- [`crypto\mbedtls_asn1_get_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L28195) — Прочитать тег битовой строки ASN.1 и её значение.
- [`crypto\mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/bindings/crypto.lm2#L28196) — Прочитать тег битовой строки ASN.1 без неиспользуемых битов и её значение.
- [`crypto\mbedtls_asn1_get_bool`](../../docs/core_catalog/bindings/crypto.lm2#L28197) — Прочитать логический тег ASN.1 и его значение.
- [`crypto\mbedtls_asn1_get_enum`](../../docs/core_catalog/bindings/crypto.lm2#L28198) — Прочитать тег перечисления ASN.1 и его значение.
- [`crypto\mbedtls_asn1_get_int`](../../docs/core_catalog/bindings/crypto.lm2#L28199) — Прочитать целочисленный тег ASN.1 и его значение.
- [`crypto\mbedtls_asn1_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L28200) — Получить длину элемента ASN.1.
- [`crypto\mbedtls_asn1_get_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L28201) — Прочитать целочисленный тег ASN.1 и его значение.
- [`crypto\mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L28202) — Разобрать ASN.1 `SEQUENCE OF <tag>` на элементы.
- [`crypto\mbedtls_asn1_get_tag`](../../docs/core_catalog/bindings/crypto.lm2#L28203) — Получить тег и длину элемента.
- [`crypto\mbedtls_asn1_sequence_free`](../../docs/core_catalog/bindings/crypto.lm2#L28204) — Освободить связный список последовательности ASN.1, включая первый элемент.
- [`crypto\mbedtls_asn1_store_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L28205) — Создать или найти элемент `named_data` по OID для записи в последовательность или список.
- [`crypto\mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L28206) — Обойти контейнер ASN.1 `SEQUENCE`, вызывая callback для каждого элемента.

### Запись ASN.1

Запись кодирует значения с их тегами и длинами в выходной буфер.

| Аргументы | Назначение и применение |
| --- | --- |
| `p`, `start` | `p` указывает на текущую позицию в выходном буфере и сдвигается к его началу при записи. `start` задаёт нижнюю границу; первый `p` устанавливают за концом доступного буфера. |
| `buf`, `size`, `text`, `text_len`, `oid`, `oid_len` | Это входные байты, текст или двоичный `oid`, которые требуется записать. `size`/`text_len`/`oid_len` задают длину источника в байтах. |
| `bits`, `tag`, `len` | `bits` задаёт длину входной bit string в битах. `tag` и `len` — записываемые значения ASN.1 `tag` и length. |
| `X`, `val`, `boolean` | `X` — неотрицательное MPI; `val` — целое, `boolean` — 0 или 1. Значение кодируется в выходной буфер. |
| `par_len`, `has_par` | `par_len` — длина уже записанных параметров AlgorithmIdentifier. В ext-форме `has_par` = 0 требует `par_len` = 0; `has_par` = 1 при нулевой длине записывает NULL. |

Результат — число записанных байтов либо отрицательный код ошибки. Следующий вызов продолжает запись с обновлённого `p`.

- [`crypto\mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L28207) — Записать последовательность `AlgorithmIdentifier` в формате ASN.1.
- [`crypto\mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28208) — Записать последовательность `AlgorithmIdentifier` в формате ASN.1.
- [`crypto\mbedtls_asn1_write_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L28209) — Записать тег битовой строки `MBEDTLS_ASN1_BIT_STRING` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_bool`](../../docs/core_catalog/bindings/crypto.lm2#L28210) — Записать логический тег `MBEDTLS_ASN1_BOOLEAN` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_enum`](../../docs/core_catalog/bindings/crypto.lm2#L28211) — Записать тег перечисления `MBEDTLS_ASN1_ENUMERATED` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/bindings/crypto.lm2#L28212) — Записать строку в формате ASN.1 с тегом `IA5String` (`MBEDTLS_ASN1_IA5_STRING`).
- [`crypto\mbedtls_asn1_write_int`](../../docs/core_catalog/bindings/crypto.lm2#L28213) — Записать целочисленный тег `MBEDTLS_ASN1_INTEGER` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_len`](../../docs/core_catalog/bindings/crypto.lm2#L28214) — Записать поле длины в формате ASN.1.
- [`crypto\mbedtls_asn1_write_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L28215) — Записать число произвольной точности с тегом `MBEDTLS_ASN1_INTEGER` в формате ASN.1.
- [`crypto\mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L28216) — Записать тег именованной битовой строки `MBEDTLS_ASN1_BIT_STRING` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_null`](../../docs/core_catalog/bindings/crypto.lm2#L28217) — Записать тег `NULL` (`MBEDTLS_ASN1_NULL`) без данных в формате ASN.1.
- [`crypto\mbedtls_asn1_write_octet_string`](../../docs/core_catalog/bindings/crypto.lm2#L28218) — Записать тег строки октетов `MBEDTLS_ASN1_OCTET_STRING` и значение в формате ASN.1.
- [`crypto\mbedtls_asn1_write_oid`](../../docs/core_catalog/bindings/crypto.lm2#L28219) — Записать тег OID (`MBEDTLS_ASN1_OID`) и данные в формате ASN.1.
- [`crypto\mbedtls_asn1_write_printable_string`](../../docs/core_catalog/bindings/crypto.lm2#L28220) — Записать строку в формате ASN.1 с тегом `PrintableString` (`MBEDTLS_ASN1_PRINTABLE_STRING`).
- [`crypto\mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L28221) — Записать необработанные данные буфера.
- [`crypto\mbedtls_asn1_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L28222) — Записать тег ASN.1 в формате ASN.1.
- [`crypto\mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/bindings/crypto.lm2#L28223) — Записать строку в формате ASN.1 с заданным тегом кодировки.
- [`crypto\mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/bindings/crypto.lm2#L28224) — Записать строку UTF-8 в формате ASN.1 с тегом `UTF8String` (`MBEDTLS_ASN1_UTF8_STRING`).

### Текстовые и двоичные представления

Преобразования меняют представление байтов; выходной буфер должен вмещать закодированное значение.

| Аргументы | Назначение и применение |
| --- | --- |
| `src`, `slen`, `dst`, `dlen`, `olen` | Входные байты и длина; выходной буфер, его ёмкость и записанная/требуемая длина для Base64 Mbed TLS. В `get_oid_by_*` `olen` получает длину возвращённого `oid`. |
| `bin`, `bin_len`, `bin_maxlen`, `hex`, `hex_len`, `hex_maxlen`, `b64`, `b64_len`, `b64_maxlen` | Двоичное и текстовое представления: encode читает `bin`, decode записывает `bin`. Длины и ёмкости заданы в байтах; при decode `bin_len` получает число записанных байт. |
| `ignore`, `hex_end`, `b64_end`, `variant` | `ignore` перечисляет пропускаемые символы; `*_end` получает позицию окончания разбора. `variant` выбирает алфавит Base64 и наличие padding. |
| `ip`, `ip_len_`, `ip_maxlen` | `ip2bin` читает до `ip_len_` байт `ip`-адреса и записывает 16 байт в `bin`; IPv4 получает IPv4-mapped представление. `bin2ip` читает 16 байт и пишет строку в `ip` ёмкостью `ip_maxlen`. |
| `oid`, `oid_str`, `short_name`, `desc`, `grp_id`, `md_alg`, `pk_alg`, `ext_type`, `size` | `oid` и числовая строка `oid`; функции `get_*` возвращают имя/описание или идентификатор алгоритма. `get_oid_by_*` выполняют обратное преобразование. `size` — ёмкость выходного текста либо длина входного `oid_str` в `from_numeric_string`. |
| `ctx`, `header`, `footer`, `data`, `pwd`, `pwdlen`, `use_len` | Состояние PEM, граничные строки и входной текст; `pwd`/`pwdlen` задают пароль. `use_len` получает число использованных входных байт. |
| `der_data`, `der_len`, `buf`, `buf_len`, `buflen` | DER-вход и длина для записи PEM; `buf` — выход, `buf_len` — ёмкость. `pem_get_buffer` возвращает внутренний буфер, а `buflen` получает его длину. Для вывода `oid` `buf` — текстовый выход. |
| `verbose` | Включает вывод результатов самопроверки. |

- [`crypto\mbedtls_base64_decode`](../../docs/core_catalog/bindings/crypto.lm2#L28225) — Декодировать буфер Base64.
- [`crypto\mbedtls_base64_encode`](../../docs/core_catalog/bindings/crypto.lm2#L28226) — Закодировать буфер в Base64.
- [`crypto\mbedtls_base64_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28227)
- [`crypto\mbedtls_oid_from_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L28604) — Закодировать строку ASN.1 OID с десятичными числами через точку: например, `1.2.840.113549` в `\x2A\x86\x48\x86\xF7\x0D`.
- [`crypto\mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/bindings/crypto.lm2#L28605) — Получить короткое имя по OID атрибута X.509, например `CN` для X520 Common Name.
- [`crypto\mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/bindings/crypto.lm2#L28606) — Получить описание по OID политики сертификата.
- [`crypto\mbedtls_oid_get_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L28608) — Преобразовать OID `NamedCurve` в идентификатор группы EC.
- [`crypto\mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L28609) — Преобразовать OID `AlgorithmIdentifier` в идентификатор группы EC для кривых, кодируемых непосредственно на этом уровне.
- [`crypto\mbedtls_oid_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28611) — Получить `md_type` по OID хеш-алгоритма.
- [`crypto\mbedtls_oid_get_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L28613) — Преобразовать ASN.1 OID в числовую строку: например, `\x2A\x86\x48\x86\xF7\x0D` в `1.2.840.113549`.
- [`crypto\mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L28614) — Преобразовать идентификатор группы EC в OID `NamedCurve`.
- [`crypto\mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L28615) — Преобразовать идентификатор группы EC в OID `AlgorithmIdentifier` для кривых, кодируемых непосредственно на этом уровне.
- [`crypto\mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/bindings/crypto.lm2#L28616) — Получить OID хеш-алгоритма по `md_type`.
- [`crypto\mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28617) — Получить OID `PublicKeyAlgorithm` по `pk_type`.
- [`crypto\mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28618) — Получить OID `SignatureAlgorithm` по `md_type` и `pk_type`.
- [`crypto\mbedtls_oid_get_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28619) — Получить `pk_type` по OID `PublicKeyAlgorithm`.
- [`crypto\mbedtls_oid_get_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28621) — Получить `md_type` и `pk_type` по OID `SignatureAlgorithm`.
- [`crypto\mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/bindings/crypto.lm2#L28622) — Получить описание по OID `SignatureAlgorithm`.
- [`crypto\mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L28623) — Преобразовать OID расширения X.509 в локальные значения.
- [`crypto\mbedtls_pem_free`](../../docs/core_catalog/bindings/crypto.lm2#L28624) — Освободить память контекста PEM.
- [`crypto\mbedtls_pem_get_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L28625) — Получить указатель на декодированные двоичные данные контекста PEM.
- [`crypto\mbedtls_pem_init`](../../docs/core_catalog/bindings/crypto.lm2#L28626)
- [`crypto\mbedtls_pem_read_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L28627) — Прочитать данные PEM из буфера и сохранить результат в буферах заданного контекста.
- [`crypto\mbedtls_pem_write_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L28628) — Преобразовать буфер DER в буфер PEM.
- [`crypto\base642bin`](../../docs/core_catalog/bindings/crypto.lm2#L27369)
- [`crypto\base64_encoded_len`](../../docs/core_catalog/bindings/crypto.lm2#L27370)
- [`crypto\bin2base64`](../../docs/core_catalog/bindings/crypto.lm2#L27371)
- [`crypto\bin2hex`](../../docs/core_catalog/bindings/crypto.lm2#L27372)
- [`crypto\bin2ip`](../../docs/core_catalog/bindings/crypto.lm2#L27373)
- [`crypto\hex2bin`](../../docs/core_catalog/bindings/crypto.lm2#L28157)
- [`crypto\ip2bin`](../../docs/core_catalog/bindings/crypto.lm2#L28160)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
