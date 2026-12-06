# Сертификаты

Сертификаты — библиотека Mbed TLS.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto\certificate`.

Сертификат связывает открытый ключ с описанием владельца и подписью выдавшей стороны. Обычная последовательность: разобрать сертификаты, задать доверенные корни и проверить цепочку; создание сертификата использует отдельный контекст записи.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L406) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |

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

- [`crypto\certificate\mbedtls_x509_crl_parse`](../../docs/core_catalog/bindings/crypto.lm2#L592)

  Parse one or more CRLs and append them to the chained list

  **Результат:** 0 if successful, or a specific X509 or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_parse(chain := input_chain; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crl.c:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crl.c#L502) · [x509_crl.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crl.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0d14d1fdf19ffc4e).

- [`crypto\certificate\mbedtls_x509_crl_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L601)

  Parse a DER-encoded CRL and append it to the chained list

  **Результат:** 0 if successful, or a specific X509 or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_parse_der(chain := input_chain; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crl.c:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crl.c#L280) · [x509_crl.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crl.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c6bc1fc6a3b6ba75).

- [`crypto\certificate\mbedtls_x509_crl_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L576)

  Load one or more CRLs and append them to the chained list

  **Результат:** 0 if successful, or a specific X509 or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_parse_file(chain := input_chain; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crl.c:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crl.c#L564) · [x509_crl.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crl.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f0c7221f1541f815).

- [`crypto\certificate\mbedtls_x509_crt_parse`](../../docs/core_catalog/bindings/crypto.lm2#L675)

  Parse one DER-encoded or one or more concatenated PEM-encoded certificates and add them to the chained list.

  **Результат:** `0` if all certificates were parsed successfully.
  The (positive) number of certificates that couldn't
  be parsed if parsing was partly successful (see above).
  A negative X509 or PEM error code otherwise.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse(chain := input_chain; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.c:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crt.c#L1395) · [x509_crt.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L495)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_46af47601ae07962).

- [`crypto\certificate\mbedtls_x509_crt_parse_cn_inet_pton`](../../docs/core_catalog/bindings/crypto.lm2#L469)

  This function parses a CN string as an IP address.

  **Результат:** Length of binary IP address; num bytes written to target.
  `0` on failure to parse CN string as an IP address.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_cn_inet_pton(cn := input_cn; dst := input_dst)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L470) · [x509.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_24251fc87af1a86b).

- [`crypto\certificate\mbedtls_x509_crt_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L686)

  Parse a single DER formatted certificate and add it to the end of the provided chained list.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_der(chain := input_chain; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L344) · [x509_crt.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L368)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0da59d2cf804a7f2).

- [`crypto\certificate\mbedtls_x509_crt_parse_der_nocopy`](../../docs/core_catalog/bindings/crypto.lm2#L700)

  Parse a single DER formatted certificate and add it to the end of the provided chained list. This is a variant of mbedtls_x509_crt_parse_der() which takes temporary ownership of the CRT buffer until the CRT is destroyed.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_der_nocopy(chain := input_chain; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L460) · [x509_crt.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L491)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_433306324dbb20ac).

- [`crypto\certificate\mbedtls_x509_crt_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/crypto.lm2#L656)

  Parse a single DER formatted certificate and add it to the end of the provided chained list.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_der_with_ext_cb(chain := input_chain; buf := input_buf; buflen := input_buflen; make_copy := input_make_copy; cb := input_cb; p_ctx := input_p_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L409) · [x509_crt.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_802123720bb77952).

- [`crypto\certificate\mbedtls_x509_crt_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L618)

  Load one or more certificates and add them to the chained list. Parses permissively. If some certificates can be parsed, the result is the number of failed certificates it encountered. If none complete correctly, the first error is returned.

  **Результат:** 0 if all certificates parsed successfully, a positive number
  if partly successful or a specific X509 or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_file(chain := input_chain; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.c:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crt.c#L1510) · [x509_crt.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e8c091efbdc9a5f5).

- [`crypto\certificate\mbedtls_x509_crt_parse_path`](../../docs/core_catalog/bindings/crypto.lm2#L629)

  Load one or more certificate files from a path and add them to the chained list. Parses permissively. If some certificates can be parsed, the result is the number of failed certificates it encountered. If none complete correctly, the first error is returned.

  **Результат:** 0 if all certificates parsed successfully, a positive number
  if partly successful or a specific X509 or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_path(chain := input_chain; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L551) · [x509_crt.h:564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L564)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5420826c97e8cd42).

- [`crypto\certificate\mbedtls_x509_csr_parse`](../../docs/core_catalog/bindings/crypto.lm2#L874)

  Load a Certificate Signing Request (CSR), DER or PEM format

  **Результат:** 0 if successful, or a specific X509 or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse(csr := input_csr; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.c:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_csr.c#L460) · [x509_csr.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L156)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_92df9c82198c8ad1).

- [`crypto\certificate\mbedtls_x509_csr_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L883)

  Load a Certificate Signing Request (CSR) in DER format

  **Результат:** 0 if successful, or a specific X509 error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse_der(csr := input_csr; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.c:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_csr.c#L440) · [x509_csr.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f6ffc56bfee9c539).

- [`crypto\certificate\mbedtls_x509_csr_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/crypto.lm2#L858)

  Load a Certificate Signing Request (CSR) in DER format

  **Результат:** 0 if successful, or a specific X509 error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse_der_with_ext_cb(csr := input_csr; buf := input_buf; buflen := input_buflen; cb := input_cb; p_ctx := input_p_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.c:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_csr.c#L449) · [x509_csr.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ba4458dff67d7ee).

- [`crypto\certificate\mbedtls_x509_csr_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L838)

  Load a Certificate Signing Request (CSR)

  **Результат:** 0 if successful, or a specific X509 or PEM error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse_file(csr := input_csr; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.c:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_csr.c#L510) · [x509_csr.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2aab7b3a8197bbc1).

- [`crypto\certificate\mbedtls_x509write_crt_der`](../../docs/core_catalog/bindings/crypto.lm2#L1032)

  Write a built up certificate to a X509 DER structure Note: data is written at the end of the buffer! Use the return value to determine where you should start using the buffer

  **Результат:** length of data written if successful, or a specific
  error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_der(ctx := input_ctx; buf := input_buf; size := input_size; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1161) · [x509_crt.h:1178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_14865bc8a9d3f1f7).

- [`crypto\certificate\mbedtls_x509write_crt_pem`](../../docs/core_catalog/bindings/crypto.lm2#L1043)

  Write a built up certificate to a X509 PEM string

  **Результат:** 0 if successful, or a specific error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_pem(ctx := input_ctx; buf := input_buf; size := input_size; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1183) · [x509_crt.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0a5126e6e7f715b5).

- [`crypto\certificate\mbedtls_x509write_csr_der`](../../docs/core_catalog/bindings/crypto.lm2#L1204)

  Write a CSR (Certificate Signing Request) to a DER structure Note: data is written at the end of the buffer! Use the return value to determine where you should start using the buffer

  **Результат:** length of data written if successful, or a specific
  error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_der(ctx := input_ctx; buf := input_buf; size := input_size; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L333) · [x509_csr.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9be479a90fcb0045).

- [`crypto\certificate\mbedtls_x509write_csr_pem`](../../docs/core_catalog/bindings/crypto.lm2#L1215)

  Write a CSR (Certificate Signing Request) to a PEM string

  **Результат:** 0 if successful, or a specific error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_pem(ctx := input_ctx; buf := input_buf; size := input_size; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L356) · [x509_csr.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L370)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d47edfdbcd379da).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

`san_buf` содержит одно закодированное Subject Alternative Name; `san` принимает разобранное значение.

- [`crypto\certificate\mbedtls_x509_parse_subject_alt_name`](../../docs/core_catalog/bindings/crypto.lm2#L487)

  This function parses an item in the SubjectAlternativeNames extension. Please note that this function might allocate additional memory for a subject alternative name, thus mbedtls_x509_free_subject_alt_name has to be called to dispose of this additional memory afterwards.

  **Результат:** `0` on success
  #MBEDTLS_ERR_X509_FEATURE_UNAVAILABLE for an unsupported
  SAN type.
  Another negative value for any other failure.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_parse_subject_alt_name(san_buf := input_san_buf; san := input_san)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L429) · [x509.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f6819595785594db).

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

- [`crypto\certificate\mbedtls_x509_crl_free`](../../docs/core_catalog/bindings/crypto.lm2#L1396)

  Unallocate all CRL data

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_free(crl := input_crl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crl.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crl.h#L170) · [x509_crl.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crl.h#L175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_21b0539b97e3cbd4).

- [`crypto\certificate\mbedtls_x509_crl_info`](../../docs/core_catalog/bindings/crypto.lm2#L1320)

  Returns an informational string about the CRL.

  **Результат:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_info(buf := input_buf; size := input_size; prefix := input_prefix; crl := input_crl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crl.c:586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crl.c#L586) · [x509_crl.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crl.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f3bd39e26a9d82a4).

- [`crypto\certificate\mbedtls_x509_crl_init`](../../docs/core_catalog/bindings/crypto.lm2#L1402)

  Initialize a CRL (chain)

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_init(crl := input_crl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crl.c:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crl.c#L661) · [x509_crl.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crl.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1fc84afa09cee249).

- [`crypto\certificate\mbedtls_x509_crt_check_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L517)

  Check usage of certificate against extendedKeyUsage.

  **Результат:** 0 if this use of the certificate is allowed,
  MBEDTLS_ERR_X509_BAD_INPUT_DATA if not.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_check_extended_key_usage(crt := input_crt; usage_oid := input_usage_oid; usage_len := input_usage_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L845) · [x509_crt.h:858](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L858)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0297778ad745001b).

- [`crypto\certificate\mbedtls_x509_crt_check_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L548)

  Check usage of certificate against keyUsage extension.

  **Результат:** 0 is these uses of the certificate are allowed,
  MBEDTLS_ERR_X509_BAD_INPUT_DATA if the keyUsage extension
  is present but does not match the usage argument.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_check_key_usage(crt := input_crt; usage := input_usage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L821) · [x509_crt.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L842)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_05e0434116dbfcfc).

- [`crypto\certificate\mbedtls_x509_crt_is_revoked`](../../docs/core_catalog/bindings/crypto.lm2#L501)

  Verify the certificate revocation status

  **Результат:** 1 if the certificate is revoked, 0 otherwise

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_is_revoked(crt := input_crt; crl := input_crl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.c:1992](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crt.c#L1992) · [x509_crt.h:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L863)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5eb58b4ce8e2f6d4).

- [`crypto\certificate\mbedtls_x509_crt_verify`](../../docs/core_catalog/bindings/crypto.lm2#L794)

  Verify a chain of certificates.

  **Результат:** `0` if the chain is valid with respect to the
  passed CN, CAs, CRLs and security profile.
  #MBEDTLS_ERR_X509_CERT_VERIFY_FAILED in case the
  certificate chain verification failed. In this case,
  Another negative error code in case of a fatal error
  encountered during the verification process.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify(crt := input_crt; trust_ca := input_trust_ca; ca_crl := input_ca_crl; cn := input_cn; flags := input_flags; f_vrfy := input_f_vrfy; p_vrfy := input_p_vrfy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.c:3156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crt.c#L3156) · [x509_crt.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1b984ac7c7a573ad).

- [`crypto\certificate\mbedtls_x509_crt_verify_info`](../../docs/core_catalog/bindings/crypto.lm2#L1338)

  Returns an informational string about the verification status of a certificate.

  **Результат:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_info(buf := input_buf; size := input_size; prefix := input_prefix; flags := input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L584) · [x509_crt.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L596)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1027134d524bac1c).

- [`crypto\certificate\mbedtls_x509_crt_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L762)

  Restartable version of `mbedtls_crt_verify_with_profile`()

  **Результат:** See `mbedtls_crt_verify_with_profile`(), or
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_restartable(crt := input_crt; trust_ca := input_trust_ca; ca_crl := input_ca_crl; profile := input_profile; cn := input_cn; flags := input_flags; f_vrfy := input_f_vrfy; p_vrfy := input_p_vrfy; rs_ctx := input_rs_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L719) · [x509_crt.h:745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L745)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bf959222658cea2d).

- [`crypto\certificate\mbedtls_x509_crt_verify_with_ca_cb`](../../docs/core_catalog/bindings/crypto.lm2#L730)

  Version of `mbedtls_x509_crt_verify_with_profile`() which uses a callback to acquire the list of trusted CA certificates.

  **Результат:** See `mbedtls_crt_verify_with_profile`().

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_with_ca_cb(crt := input_crt; f_ca_cb := input_f_ca_cb; p_ca_cb := input_p_ca_cb; profile := input_profile; cn := input_cn; flags := input_flags; f_vrfy := input_f_vrfy; p_vrfy := input_p_vrfy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.c:3191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crt.c#L3191) · [x509_crt.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_acd863fb984df0ea).

- [`crypto\certificate\mbedtls_x509_crt_verify_with_profile`](../../docs/core_catalog/bindings/crypto.lm2#L824)

  Verify a chain of certificates with respect to a configurable security profile.

  **Результат:** `0` if the chain is valid with respect to the
  passed CN, CAs, CRLs and security profile.
  #MBEDTLS_ERR_X509_CERT_VERIFY_FAILED in case the
  certificate chain verification failed. In this case,
  Another negative error code in case of a fatal error
  encountered during the verification process.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_with_profile(crt := input_crt; trust_ca := input_trust_ca; ca_crl := input_ca_crl; profile := input_profile; cn := input_cn; flags := input_flags; f_vrfy := input_f_vrfy; p_vrfy := input_p_vrfy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.c:3173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crt.c#L3173) · [x509_crt.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L677)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b361e6572d506f7b).

<a id="purpose-writing"></a>
## Создание и запись сертификатов

Заполняют поля и расширения, задают ключ подписи, затем получают выходной PEM или DER.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`csr` — разобранный certificate request; `ctx` — writer сертификата или request. Free освобождает ресурсы объекта своего типа.

- [`crypto\certificate\mbedtls_x509_csr_free`](../../docs/core_catalog/bindings/crypto.lm2#L1444)

  Unallocate all CSR data

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_free(csr := input_csr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L212) · [x509_csr.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L217)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_51658d764a5b20e8).

- [`crypto\certificate\mbedtls_x509write_crt_free`](../../docs/core_catalog/bindings/crypto.lm2#L1503)

  Free the contents of a CRT write context

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1154) · [x509_crt.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b57c28bc8a9f0654).

- [`crypto\certificate\mbedtls_x509write_csr_free`](../../docs/core_catalog/bindings/crypto.lm2#L1519)

  Free the contents of a CSR context

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L326) · [x509_csr.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L331)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_129bd39656e7070d).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `csr` | Разобранный `csr`, сведения о котором выводятся. |
| `buf`, `size`, `prefix` | Выходной текст, ёмкость буфера в байтах и префикс каждой строки. |

- [`crypto\certificate\mbedtls_x509_csr_info`](../../docs/core_catalog/bindings/crypto.lm2#L1284)

  Returns an informational string about the CSR.

  **Результат:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_info(buf := input_buf; size := input_size; prefix := input_prefix; csr := input_csr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.c:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_csr.c#L534) · [x509_csr.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L189)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f6b08930795f386).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`csr` или `ctx` указывает на выделенное место для request/parser/writer; init подготавливает соответствующий объект.

- [`crypto\certificate\mbedtls_x509_csr_init`](../../docs/core_catalog/bindings/crypto.lm2#L1450)

  Initialize a CSR

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_init(csr := input_csr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L205) · [x509_csr.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_29b7bbdb871e3583).

- [`crypto\certificate\mbedtls_x509write_crt_init`](../../docs/core_catalog/bindings/crypto.lm2#L1509)

  Initialize a CRT writing context

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509write_crt.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509write_crt.c#L7) · [x509_crt.h:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L934)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b3bbf422f5ac1ae8).

- [`crypto\certificate\mbedtls_x509write_csr_init`](../../docs/core_catalog/bindings/crypto.lm2#L1525)

  Initialize a CSR context

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509write_csr.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509write_csr.c#L7) · [x509_csr.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_746b5949d70f3de1).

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

- [`crypto\certificate\mbedtls_x509write_crt_set_authority_key_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L1486)

  Set the authorityKeyIdentifier extension for a CRT Requires that mbedtls_x509write_crt_set_issuer_key() has been called before

  **Результат:** 0 if successful, or a MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_authority_key_identifier(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1105) · [x509_crt.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_03e6724b606f7383).

- [`crypto\certificate\mbedtls_x509write_crt_set_basic_constraints`](../../docs/core_catalog/bindings/crypto.lm2#L1099)

  Set the basicConstraints extension for a CRT

  **Результат:** 0 if successful, or a MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_basic_constraints(ctx := input_ctx; is_ca := input_is_ca; max_pathlen := input_max_pathlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1079) · [x509_crt.h:1090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1090)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3247c7e90639ebc3).

- [`crypto\certificate\mbedtls_x509write_crt_set_ext_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L966)

  Set the Extended Key Usage Extension (e.g. MBEDTLS_OID_SERVER_AUTH)

  **Результат:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_ext_key_usage(ctx := input_ctx; exts := input_exts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1129) · [x509_crt.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c504870534cd20f1).

- [`crypto\certificate\mbedtls_x509write_crt_set_extension`](../../docs/core_catalog/bindings/crypto.lm2#L951)

  Generic function to add to or replace an extension in the CRT

  **Результат:** 0 if successful, or a MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_extension(ctx := input_ctx; oid := input_oid; oid_len := input_oid_len; critical := input_critical; val := input_val; val_len := input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1061) · [x509_crt.h:1074](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1074)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ee2b3155101d06dc).

- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_key`](../../docs/core_catalog/bindings/crypto.lm2#L1111)

  Set the issuer key used for signing the certificate

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_issuer_key(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1044](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1044) · [x509_crt.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1050)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9b843348583e6a46).

- [`crypto\certificate\mbedtls_x509write_crt_set_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1132)

  Set the Key Usage Extension flags (e.g. MBEDTLS_X509_KU_DIGITAL_SIGNATURE | MBEDTLS_X509_KU_KEY_CERT_SIGN)

  **Результат:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_key_usage(ctx := input_ctx; key_usage := input_key_usage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1117) · [x509_crt.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_948b26ce13043c87).

- [`crypto\certificate\mbedtls_x509write_crt_set_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L1069)

  Set the MD algorithm to use for the signature (e.g. MBEDTLS_MD_SHA1)

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_md_alg(ctx := input_ctx; md_alg := input_md_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1052) · [x509_crt.h:1059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1059)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_476b90a269518701).

- [`crypto\certificate\mbedtls_x509write_crt_set_ns_cert_type`](../../docs/core_catalog/bindings/crypto.lm2#L1057)

  Set the Netscape Cert Type flags (e.g. MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT | MBEDTLS_X509_NS_CERT_TYPE_EMAIL)

  **Результат:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_ns_cert_type(ctx := input_ctx; ns_cert_type := input_ns_cert_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1142) · [x509_crt.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_534527cac3f2b72e).

- [`crypto\certificate\mbedtls_x509write_crt_set_serial`](../../docs/core_catalog/bindings/crypto.lm2#L994)

  Set the serial number for a Certificate.

  **Результат:** 0 if successful

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_serial(ctx := input_ctx; serial := input_serial)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L952) · [x509_crt.h:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55fa5ddbe796efab).

- [`crypto\certificate\mbedtls_x509write_crt_set_serial_raw`](../../docs/core_catalog/bindings/crypto.lm2#L1011)

  Set the serial number for a Certificate.

  **Результат:** 0 if successful, or
  MBEDTLS_ERR_X509_BAD_INPUT_DATA if the provided input buffer
  is too big (longer than MBEDTLS_X509_RFC5280_MAX_SERIAL_LEN)

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_serial_raw(ctx := input_ctx; serial := input_serial; serial_len := input_serial_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L973) · [x509_crt.h:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d10d8293e34a0524).

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key`](../../docs/core_catalog/bindings/crypto.lm2#L1118)

  Set the subject public key for the certificate

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_key(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1036) · [x509_crt.h:1042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4495b8b088474909).

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L1494)

  Set the subjectKeyIdentifier extension for a CRT Requires that mbedtls_x509write_crt_set_subject_key() has been called before

  **Результат:** 0 if successful, or a MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_key_identifier(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1094) · [x509_crt.h:1103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ddab7ee83b58725f).

- [`crypto\certificate\mbedtls_x509write_crt_set_validity`](../../docs/core_catalog/bindings/crypto.lm2#L929)

  Set the validity period for a Certificate Timestamps should be in string format for UTC timezone i.e. "YYYYMMDDhhmmss" e.g. "20131231235959" for December 31st 2013 at 23:59:59

  **Результат:** 0 if timestamp was parsed successfully, or
  a specific error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_validity(ctx := input_ctx; not_before := input_not_before; not_after := input_not_after)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L989) · [x509_crt.h:1003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1003)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9b9e3543540394c6).

- [`crypto\certificate\mbedtls_x509write_csr_set_extension`](../../docs/core_catalog/bindings/crypto.lm2#L1169)

  Generic function to add to or replace an extension in the CSR

  **Результат:** 0 if successful, or a MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_extension(ctx := input_ctx; oid := input_oid; oid_len := input_oid_len; critical := input_critical; val := input_val; val_len := input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L308) · [x509_csr.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L321)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a97c6f41e8353990).

- [`crypto\certificate\mbedtls_x509write_csr_set_key`](../../docs/core_catalog/bindings/crypto.lm2#L1266)

  Set the key for a CSR (public key will be included, private key used to sign the CSR when writing it)

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_key(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L245) · [x509_csr.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0933532e21e7f696).

- [`crypto\certificate\mbedtls_x509write_csr_set_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1229)

  Set the Key Usage Extension flags (e.g. MBEDTLS_X509_KU_DIGITAL_SIGNATURE | MBEDTLS_X509_KU_KEY_CERT_SIGN)

  **Результат:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_key_usage(ctx := input_ctx; key_usage := input_key_usage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L263) · [x509_csr.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9bc2077bfa830330).

- [`crypto\certificate\mbedtls_x509write_csr_set_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L1254)

  Set the MD algorithm to use for the signature (e.g. MBEDTLS_MD_SHA1)

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_md_alg(ctx := input_ctx; md_alg := input_md_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L254) · [x509_csr.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_70e7080c35764806).

- [`crypto\certificate\mbedtls_x509write_csr_set_ns_cert_type`](../../docs/core_catalog/bindings/crypto.lm2#L1242)

  Set the Netscape Cert Type flags (e.g. MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT | MBEDTLS_X509_NS_CERT_TYPE_EMAIL)

  **Результат:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_ns_cert_type(ctx := input_ctx; ns_cert_type := input_ns_cert_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L296) · [x509_csr.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L305)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cb91089e7589546b).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx` | Объект записи сертификата/CSR, в который заносятся поля. |
| `issuer_name`, `subject_name` | Имя издателя/субъекта в виде строки атрибутов DN, например `CN=example,O=Example`. |
| `san_list` | Список альтернативных имён субъекта для расширения SAN. |
| `version` | Код версии `MBEDTLS_X509_CRT_VERSION_*`. |

- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_name`](../../docs/core_catalog/bindings/crypto.lm2#L898)

  Set the issuer name for a Certificate Issuer names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS CA"

  **Результат:** 0 if issuer name was parsed successfully, or
  a specific error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_issuer_name(ctx := input_ctx; issuer_name := input_issuer_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1006) · [x509_crt.h:1018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1018)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ff5f2ca2b133055e).

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_alternative_name`](../../docs/core_catalog/bindings/crypto.lm2#L980)

  Set Subject Alternative Name

  **Результат:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_alternative_name(ctx := input_ctx; san_list := input_san_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L232) · [x509_crt.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_407dcc0b3988c4e7).

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_name`](../../docs/core_catalog/bindings/crypto.lm2#L912)

  Set the subject name for a Certificate Subject names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS Server 1"

  **Результат:** 0 if subject name was parsed successfully, or
  a specific error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_name(ctx := input_ctx; subject_name := input_subject_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1021) · [x509_crt.h:1033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L1033)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e1ea0f1e05ce5e0e).

- [`crypto\certificate\mbedtls_x509write_crt_set_version`](../../docs/core_catalog/bindings/crypto.lm2#L1082)

  Set the version for a Certificate Default: MBEDTLS_X509_CRT_VERSION_3

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_version(ctx := input_ctx; version := input_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L941) · [x509_crt.h:949](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L949)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b62a65e226a8b98a).

- [`crypto\certificate\mbedtls_x509write_csr_set_subject_alternative_name`](../../docs/core_catalog/bindings/crypto.lm2#L1183)

  Set Subject Alternative Name

  **Результат:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_subject_alternative_name(ctx := input_ctx; san_list := input_san_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L282) · [x509_csr.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cafe7e3533775b2d).

- [`crypto\certificate\mbedtls_x509write_csr_set_subject_name`](../../docs/core_catalog/bindings/crypto.lm2#L1147)

  Set the subject name for a CSR Subject names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS Server 1"

  **Результат:** 0 if subject name was parsed successfully, or
  a specific error code

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_subject_name(ctx := input_ctx; subject_name := input_subject_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_csr.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L230) · [x509_csr.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_csr.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fe6f42099d19971a).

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

- [`crypto\certificate\mbedtls_x509_crt_free`](../../docs/core_catalog/bindings/crypto.lm2#L1412)

  Unallocate all certificate data

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_free(crt := input_crt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L882) · [x509_crt.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L887)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cbf9b5f159d97c14).

- [`crypto\certificate\mbedtls_x509_crt_get_ca_istrue`](../../docs/core_catalog/bindings/crypto.lm2#L417)

  Access the ca_istrue field

  **Результат:** `1` if this a CA certificate `0` otherwise.
  MBEDTLS_ERR_X509_INVALID_EXTENSIONS if the certificate does not contain
  the Optional Basic Constraint extension.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_get_ca_istrue(crt := input_crt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L919) · [x509_crt.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L929)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6c78e4f53ccd0681).

- [`crypto\certificate\mbedtls_x509_crt_has_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L532)

  Query certificate for given extension type

  **Результат:** 0 if the given extension type is not present,
  non-zero otherwise

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_has_ext_type(ctx := input_ctx; ext_type := input_ext_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.h:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L902) · [x509_crt.h:913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L913)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_699000f2ea9b5340).

- [`crypto\certificate\mbedtls_x509_crt_info`](../../docs/core_catalog/bindings/crypto.lm2#L1302)

  Returns an informational string about the certificate.

  **Результат:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_info(buf := input_buf; size := input_size; prefix := input_prefix; crt := input_crt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.c:1751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crt.c#L1751) · [x509_crt.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_309f97a65d8aeffd).

- [`crypto\certificate\mbedtls_x509_crt_init`](../../docs/core_catalog/bindings/crypto.lm2#L1418)

  Initialize a certificate (chain)

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_init(crt := input_crt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.c:3226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crt.c#L3226) · [x509_crt.h:875](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L875)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b15720dcc292eb34).

- [`crypto\certificate\mbedtls_x509_crt_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L1428)

  Free the components of a restart context

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_restart_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.c:3289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crt.c#L3289) · [x509_crt.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L895)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4db2f6af0d8766e5).

- [`crypto\certificate\mbedtls_x509_crt_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L1434)

  Initialize a restart context

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_restart_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509_crt.c:3271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509_crt.c#L3271) · [x509_crt.h:890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509_crt.h#L890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_57086e73b16227bf).

- [`crypto\certificate\mbedtls_x509_dn_get_next`](../../docs/core_catalog/bindings/crypto.lm2#L1462)

  Return the next relative DN in an X509 name.

  **Результат:** Pointer to the first attribute-value pair of the
  next RDN in sequence, or NULL if end is reached.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_dn_get_next(dn := input_dn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L343) · [x509.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4ce3df3163a60619).

- [`crypto\certificate\mbedtls_x509_dn_gets`](../../docs/core_catalog/bindings/crypto.lm2#L1370)

  Store the certificate DN in printable form into buf; no more than size characters will be written.

  **Результат:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_dn_gets(buf := input_buf; size := input_size; dn := input_dn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.c:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509.c#L808) · [x509.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L312)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6a1ea28e36e0ccf3).

- [`crypto\certificate\mbedtls_x509_free_subject_alt_name`](../../docs/core_catalog/bindings/crypto.lm2#L1473)

  Unallocate all data related to subject alternative name

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_free_subject_alt_name(san := input_san)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L463) · [x509.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L468)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_15e87e1e93d600a1).

- [`crypto\certificate\mbedtls_x509_serial_gets`](../../docs/core_catalog/bindings/crypto.lm2#L1354)

  Store the certificate serial in printable form into buf; no more than size characters will be written.

  **Результат:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_serial_gets(buf := input_buf; size := input_size; serial := input_serial)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.c:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/x509.c#L941) · [x509.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_27d7fb2f92d9ceea).

- [`crypto\certificate\mbedtls_x509_string_to_names`](../../docs/core_catalog/bindings/crypto.lm2#L1386)

  Convert the certificate DN string `name` into a linked list of mbedtls_x509_name (equivalent to mbedtls_asn1_named_data).

  **Результат:** 0 on success, or a negative error code.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_string_to_names(head := input_head; name := input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L325) · [x509.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L341)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9e93f22eaaacad15).

- [`crypto\certificate\mbedtls_x509_time_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L442)

  Compare pair of mbedtls_x509_time.

  **Результат:** < 0 if t1 is before t2
  0 if t1 equals t2
  > 0 if t1 is after t2

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_cmp(t1 := input_t1; t2 := input_t2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L376) · [x509.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5fdf193c11a623cd).

- [`crypto\certificate\mbedtls_x509_time_gmtime`](../../docs/core_catalog/bindings/crypto.lm2#L562)

  Fill mbedtls_x509_time with provided mbedtls_time_t.

  **Результат:** `0` on success
  A non-zero return value on failure.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_gmtime(tt := input_tt; now := input_now)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L389) · [x509.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a90eb9fb7a2677e7).

- [`crypto\certificate\mbedtls_x509_time_is_future`](../../docs/core_catalog/bindings/crypto.lm2#L429)

  Check a given mbedtls_x509_time against the system time and tell if it's in the future.

  **Результат:** 1 if the given time is in the future or an error occurred,
  0 otherwise.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_is_future(from := input_from)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L415) · [x509.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2db30f68c895ef4f).

- [`crypto\certificate\mbedtls_x509_time_is_past`](../../docs/core_catalog/bindings/crypto.lm2#L453)

  Check a given mbedtls_x509_time against the system time and tell if it's in the past.

  **Результат:** 1 if the given time is in the past or an error occurred,
  0 otherwise.

  **Форма вызова:**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_is_past(to := input_to)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [x509.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L401) · [x509.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/x509.h#L413)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_101ccdbd31d66311).

[Все группы операторов](../operators.ru.md)
