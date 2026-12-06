# Криптография

Криптография — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Криптографические операции разделены по задаче: защитить содержимое, проверить подлинность, согласовать ключ или получить ключ из пароля. В каждой группе сначала выбирают алгоритм и его размеры, затем подготавливают ключи и рабочее состояние; чувствительные буферы очищают после использования.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |

## Связанные группы

- [Сертификаты](crypto-certificate.ru.md) — `crypto\certificate`.

## Операции по назначению

| Раздел | Операций |
| --- | ---: |
| [Пароли и получение ключей](crypto--passwords.ru.md) | 191 |
| [Согласование ключей](crypto--key-exchange.ru.md) | 93 |
| [Асимметричное шифрование и ключи](crypto--public-key.ru.md) | 101 |
| [Симметричные шифры](crypto--symmetric.ru.md) | 223 |
| [Аутентифицированное шифрование](crypto--aead.ru.md) | 166 |
| [Проверка подлинности сообщений](crypto--mac.ru.md) | 99 |
| [Криптографические хеши](crypto--hashing.ru.md) | 195 |
| [Цифровые подписи](crypto--signatures.ru.md) | 143 |
| [Эллиптические кривые](crypto--elliptic-curves.ru.md) | 74 |
| [Кодирование и разбор](crypto--encoding.ru.md) | 67 |
| [Память и очистка секретов](crypto--memory.ru.md) | 47 |
| [Настройка и диагностика](crypto--configuration.ru.md) | 56 |

## Содержание

- [Энтропия и случайные значения](#purpose-randomness)
- [Хранение и параметры ключей](#purpose-keys)
- [Инкапсуляция ключей](#purpose-encapsulation)
- [Упаковка ключей](#purpose-key-wrap)
- [Многословная арифметика](#purpose-big-integers)
- [Идентификаторы защищённого сеанса](#purpose-session-identity)

<a id="purpose-randomness"></a>
## Энтропия и случайные значения

Источник энтропии подготавливает генератор, который выдаёт случайные байты или значения нужного диапазона.

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`ctx` — CTR-DRBG context, который free очищает и освобождает.

- [`crypto\mbedtls_ctr_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L21063)

  This function resets CTR_DRBG context to the state immediately after initial call of mbedtls_ctr_drbg_init().

  **Фрагмент исходного примера:**

  ```c

  cleanup:
      mbedtls_printf("\n");

      fclose(f);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  #endif /* MBEDTLS_CTR_DRBG_C && MBEDTLS_ENTROPY_C */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  Источник: [ctr_drbg.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L352) · [ctr_drbg.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_455beb97ea308731).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`ctx` — выделенное место под CTR-DRBG context; init подготавливает его к последующему seed.

- [`crypto\mbedtls_ctr_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L21070)

  This function initializes the CTR_DRBG context, and prepares it for mbedtls_ctr_drbg_seed() or mbedtls_ctr_drbg_free().

  **Фрагмент исходного примера:**

  ```c
  int exit_code = MBEDTLS_EXIT_FAILURE;
  mbedtls_ctr_drbg_context ctr_drbg;
  mbedtls_entropy_context entropy;
  unsigned char buf[1024];

  mbedtls_ctr_drbg_init(&ctr_drbg);

  if (argc < 2) {
      mbedtls_fprintf(stderr, "usage: %s <output filename>\n", argv[0]);
      mbedtls_exit(exit_code);
  }

  if ((f = fopen(argv[1], "wb+")) == NULL) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  Источник: [ctr_drbg.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ctr_drbg.c#L70) · [ctr_drbg.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L233)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8598684b6849903).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `p_rng`, `f_entropy`, `p_entropy` | CTR-DRBG хранит состояние в `ctx`; entropy callback вызывается с `p_entropy`. Random использует этот context как `p_rng`. |
| `output`, `output_len`, `output_size`, `olen` | Выходной буфер принимает случайные байты. Длина/ёмкость задаётся в байтах; `olen` принимает фактически полученное количество. |
| `additional`, `add_len`, `custom`, `len`, `seed`, `seed_size`, `perso`, `perso_size`, `data` | Дополнительные данные, `seed` и данные персонализации передаются отдельными буферами и длинами в байтах. |
| `path`, `verbose` | `path` выбирает файл `seed`; `verbose` включает вывод результатов самопроверки. |

- [`crypto\mbedtls_ctr_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L13876)

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED or
  #MBEDTLS_ERR_CTR_DRBG_REQUEST_TOO_BIG on failure.

  **Фрагмент исходного примера:**

  ```c
          goto cleanup;
      }
  #endif

      for (i = 0, k = 768; i < k; i++) {
          ret = mbedtls_ctr_drbg_random(&ctr_drbg, buf, sizeof(buf));
          if (ret != 0) {
              mbedtls_printf("failed!\n");
              goto cleanup;
          }

          fwrite(buf, 1, sizeof(buf), f);

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  Источник: [ctr_drbg.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L536) · [ctr_drbg.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cb40f2de2dc3a458).

- [`crypto\mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L13919)

  This function updates a CTR_DRBG instance with additional data and uses it to generate random data.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED or
  #MBEDTLS_ERR_CTR_DRBG_REQUEST_TOO_BIG on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_random_with_add(p_rng := input_p_rng; output := input_output; output_len := input_output_len; additional := input_additional; add_len := input_add_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ctr_drbg.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ctr_drbg.c#L590) · [ctr_drbg.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_67b65cc06449db03).

- [`crypto\mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L15474)

  This function reseeds the CTR_DRBG context, that is extracts data from the entropy source.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_reseed(ctx := input_ctx; additional := input_additional; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ctr_drbg.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L440) · [ctr_drbg.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L460)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d9a2dc150e1dbf82).

- [`crypto\mbedtls_ctr_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L15416)

  - The `custom` string.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED on failure.

  **Фрагмент исходного примера:**

  ```c
      mbedtls_printf("failed to open '%s' for writing.\n", argv[1]);
      mbedtls_exit(exit_code);
  }

  mbedtls_entropy_init(&entropy);
  ret = mbedtls_ctr_drbg_seed(&ctr_drbg,
                              mbedtls_entropy_func,
                              &entropy,
                              (const unsigned char *) "RANDOM_GEN",
                              10);
  if (ret != 0) {
      mbedtls_printf("failed in mbedtls_ctr_drbg_seed: %d\n", ret);
      goto cleanup;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  Источник: [ctr_drbg.c:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ctr_drbg.c#L524) · [ctr_drbg.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cc8321f9037746a5).

- [`crypto\mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10161)

  The CTR_DRBG checkup routine.

  **Результат:** `0` on success.
  `1` on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ctr_drbg.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ctr_drbg.c#L946) · [ctr_drbg.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_663ce0def68a6e3f).

- [`crypto\mbedtls_ctr_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L15458)

  This function updates the state of the CTR_DRBG context.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG if
  An error from the underlying AES cipher on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_update(ctx := input_ctx; additional := input_additional; add_len := input_add_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ctr_drbg.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ctr_drbg.c#L399) · [ctr_drbg.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L463)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e8fd8b71cf39b6f7).

- [`crypto\mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L15432)

  This function reads and updates a seed file. The seed is added to this instance.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR on file error.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED on
  reseed failure.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG if the existing
  seed file is too large.

  **Фрагмент исходного примера:**

  ```c
          goto cleanup;
      }
      mbedtls_ctr_drbg_set_prediction_resistance(&ctr_drbg, MBEDTLS_CTR_DRBG_PR_OFF);

  #if defined(MBEDTLS_FS_IO)
      ret = mbedtls_ctr_drbg_update_seed_file(&ctr_drbg, "seedfile");

      if (ret == MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR) {
          mbedtls_printf("Failed to open seedfile. Generating one.\n");
          ret = mbedtls_ctr_drbg_write_seed_file(&ctr_drbg, "seedfile");
          if (ret != 0) {
              mbedtls_printf("failed in mbedtls_ctr_drbg_write_seed_file: %d\n", ret);
              goto cleanup;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  Источник: [ctr_drbg.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L563) · [ctr_drbg.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L577)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fbb736e56d7f8197).

- [`crypto\mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L15441)

  This function writes a seed file.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR on file error.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED on reseed
  failure.

  **Фрагмент исходного примера:**

  ```c
  #if defined(MBEDTLS_FS_IO)
      ret = mbedtls_ctr_drbg_update_seed_file(&ctr_drbg, "seedfile");

      if (ret == MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR) {
          mbedtls_printf("Failed to open seedfile. Generating one.\n");
          ret = mbedtls_ctr_drbg_write_seed_file(&ctr_drbg, "seedfile");
          if (ret != 0) {
              mbedtls_printf("failed in mbedtls_ctr_drbg_write_seed_file: %d\n", ret);
              goto cleanup;
          }
      } else if (ret != 0) {
          mbedtls_printf("failed in mbedtls_ctr_drbg_update_seed_file: %d\n", ret);
          goto cleanup;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  Источник: [ctr_drbg.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L550) · [ctr_drbg.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L561)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e0a1a9b275276649).

- [`crypto\mbedtls_platform_entropy_poll`](../../docs/core_catalog/bindings/crypto.lm2#L13949)

  Platform-specific entropy poll callback

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_platform_entropy_poll(data := input_data; output := input_output; len := input_len; olen := input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [entropy.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L123) · [entropy.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9cfbd6f0266d0cf5).

- [`crypto\mbedtls_psa_inject_entropy`](../../docs/core_catalog/bindings/crypto.lm2#L11957)

  Inject an initial entropy seed for the random generator into secure storage.

  **Результат:** #PSA_SUCCESS
  The seed value was injected successfully. The random generator
  of the PSA Crypto implementation is now ready for use.
  You may now call psa_crypto_init() and use the PSA Crypto
  implementation.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_STORAGE_FAILURE
  There was a failure reading or writing from storage.
  #PSA_ERROR_NOT_PERMITTED
  The library has already been initialized. It is no longer
  possible to call this function.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_psa_inject_entropy(seed := input_seed; seed_size := input_seed_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L283) · [crypto_extra.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L352)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97fc0a479c49ae6a).

- [`crypto\psa_generate_random`](../../docs/core_catalog/bindings/crypto.lm2#L20477)

  Generate random bytes.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_generate_random(output := input_output; output_size := input_output_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:4172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4172) · [crypto.h:4196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1c3ad50ee95cf3c).

- [`crypto\psa_random_deplete`](../../docs/core_catalog/bindings/crypto.lm2#L20769)

  Force a reseed of the PSA random generator the next time it is used.

  **Результат:** #PSA_SUCCESS
  The reseed succeeded.
  #PSA_ERROR_BAD_STATE
  The PSA random generator is not active.
  #PSA_ERROR_NOT_SUPPORTED
  PSA uses an external random generator because the compilation
  option #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG is enabled. This
  configuration does not support explicit reseeding.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_random_deplete()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_extra.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L577) · [crypto_extra.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L607)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0aa06343d132812b).

- [`crypto\psa_random_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L11938)

  Force an immediate reseed of the PSA random generator.

  **Результат:** #PSA_SUCCESS
  The reseed succeeded.
  #PSA_ERROR_BAD_STATE
  The PSA random generator is not active.
  #PSA_ERROR_NOT_SUPPORTED
  PSA uses an external random generator because the compilation
  option #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG is enabled. This
  configuration does not support explicit reseeding.
  #PSA_ERROR_INSUFFICIENT_ENTROPY
  The entropy source failed.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_random_reseed(perso := input_perso; perso_size := input_perso_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L505) · [crypto_extra.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_86feaa9e93d6bd2e).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `len` | Context выбирает CTR-DRBG; `len` задаёт длину entropy или nonce в байтах для соответствующего setter. |
| `resistance`, `enabled`, `interval` | Prediction `resistance` включает reseed перед генерацией; `interval` задаёт число запросов между автоматическими reseed. |

- [`crypto\mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L15527)

  This function sets the amount of entropy grabbed on each seed or reseed.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_entropy_len(ctx := input_ctx; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ctr_drbg.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L376) · [ctr_drbg.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a342b96698870ca3).

- [`crypto\mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/bindings/crypto.lm2#L15515)

  This function sets the amount of entropy grabbed as a nonce for the initial seeding.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG if `len` is
  more than #MBEDTLS_CTR_DRBG_MAX_SEED_INPUT.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED
  if the initial seeding has already taken place.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_nonce_len(ctx := input_ctx; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ctr_drbg.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L403) · [ctr_drbg.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L422)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_949a89670e975fe7).

- [`crypto\mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L15497)

  This function turns prediction resistance on or off. The default value is off.

  **Фрагмент исходного примера:**

  ```c
                                  10);
      if (ret != 0) {
          mbedtls_printf("failed in mbedtls_ctr_drbg_seed: %d\n", ret);
          goto cleanup;
      }
      mbedtls_ctr_drbg_set_prediction_resistance(&ctr_drbg, MBEDTLS_CTR_DRBG_PR_OFF);

  #if defined(MBEDTLS_FS_IO)
      ret = mbedtls_ctr_drbg_update_seed_file(&ctr_drbg, "seedfile");

      if (ret == MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR) {
          mbedtls_printf("Failed to open seedfile. Generating one.\n");
          ret = mbedtls_ctr_drbg_write_seed_file(&ctr_drbg, "seedfile");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  Источник: [ctr_drbg.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L360) · [ctr_drbg.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L373)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_746ac519950cc840).

- [`crypto\mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L15486)

  This function sets the reseed interval.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_reseed_interval(ctx := input_ctx; interval := input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ctr_drbg.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L425) · [ctr_drbg.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_308279c8d539fe6b).

- [`crypto\psa_random_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L21969)

  Enable or disable prediction resistance in the PSA random generator.

  **Результат:** #PSA_SUCCESS
  The PSA random generator is active, and prediction resistance
  has been changed to the desired option.
  #PSA_ERROR_BAD_STATE
  The PSA random generator is not active.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  PSA uses an external random generator because the compilation
  option #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG is enabled.
  Or, the random generator only has a nonvolatile seed but no entropy
  source, and prediction resistance has been requested.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_random_set_prediction_resistance(enabled := input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L609) · [crypto_extra.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_07f3fe407b0b91ce).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `context`, `p_rng` | Состояние источника случайных байтов, требуемое соответствующим callback-интерфейсом PSA/Mbed TLS. |
| `output`, `output_size`, `output_length` | Буфер для случайных байтов, его ёмкость и выходной указатель фактически записанной длины. |

- [`crypto\mbedtls_psa_external_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L18396)

  External random generator function, implemented by the platform.

  **Результат:** #PSA_SUCCESS
  Success. The output buffer contains `output_size` bytes of
  cryptographic-quality random data, and `*output_length` is
  set to `output_size.`
  #PSA_ERROR_INSUFFICIENT_ENTROPY
  The random generator requires extra entropy and there is no
  way to obtain entropy under current environment conditions.
  This error should not happen under normal circumstances since
  this function is responsible for obtaining as much entropy as
  it needs. However implementations of this function may return
  #PSA_ERROR_INSUFFICIENT_ENTROPY if there is no way to obtain
  entropy without blocking indefinitely.
  #PSA_ERROR_HARDWARE_FAILURE
  A failure of the random generator hardware that isn't covered
  by #PSA_ERROR_INSUFFICIENT_ENTROPY.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_psa_external_get_random(context := input_context; output := input_output; output_size := input_output_size; output_length := input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L461) · [crypto_extra.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L500)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_da1c18af70c51ad9).

- [`crypto\mbedtls_psa_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L13895)

  The random generator function for the PSA subsystem.

  **Результат:** `0` on success.
  An `MBEDTLS_ERR_ENTROPY_xxx`,
  `MBEDTLS_ERR_PLATFORM_xxx,
  `MBEDTLS_ERR_CTR_DRBG_xxx` or
  `MBEDTLS_ERR_HMAC_DRBG_xxx` on error.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_psa_get_random(p_rng := input_p_rng; output := input_output; output_size := input_output_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [psa_util.c:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_util.c#L342) · [psa_util.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dc98c576d164b73a).

<a id="purpose-keys"></a>
## Хранение и параметры ключей

Атрибуты ключа задают алгоритм, размер, разрешённые применения и время жизни; импорт и экспорт работают с его представлением.

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `attributes`, `key`, `key_id`, `handle` | `attributes` хранит метаданные ключа; ID ключа/`handle` выбирает ключ, чьи свойства запрашиваются. |
| `data`, `data_size`, `data_length`, `lifetime`, `slot_number` | Выходы получают параметры группы или сведения о хранилище ключа. `data_size` — ёмкость в байтах, `data_length` — записанная длина. |
| `f`, `modes`, `types`, `oid`, `desc`, `stats` | APR crypto context `f` определяет доступные `modes`/`types`; `oid` преобразуется в описание `desc`. `stats` принимает статистику PSA. |

- [`crypto\crypto_get_block_key_modes`](../../docs/core_catalog/bindings/crypto.lm2#L312)

  Get a hash table of key modes, keyed by the name of the mode against a pointer to apr_crypto_block_key_mode_t, which in turn begins with an integer.

  **Результат:** APR_SUCCESS for success

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_get_block_key_modes(modes := input_modes; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L285) · [apr_crypto.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L294)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1287284031c59b07).

- [`crypto\crypto_get_block_key_types`](../../docs/core_catalog/bindings/crypto.lm2#L326)

  Get a hash table of key types, keyed by the name of the type against a pointer to apr_crypto_block_key_type_t, which in turn begins with an integer.

  **Результат:** APR_SUCCESS for success

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_get_block_key_types(types := input_types; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L273) · [apr_crypto.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L282)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_34fe1c2bd4bccf18).

- [`crypto\mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L10391)

  Translate Extended Key Usage OID into description

  **Результат:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_extended_key_usage(oid := input_oid; desc := input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [oid.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L664) · [oid.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L672)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_50c33fcb7711d644).

- [`crypto\mbedtls_psa_get_stats`](../../docs/core_catalog/bindings/crypto.lm2#L21578)

  Get statistics about resource consumption related to the PSA keystore.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_psa_get_stats(stats := input_stats)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L274) · [crypto_extra.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L281)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b396f17e8d85c3cc).

- [`crypto\mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/bindings/crypto.lm2#L13625)

  Platform function to obtain the location and slot number of a built-in key.

  **Результат:** #PSA_SUCCESS
  The requested key identifier designates a built-in key.
  In a multi-application configuration, the requested owner
  is allowed to access it.
  #PSA_ERROR_DOES_NOT_EXIST
  The requested key identifier is not a built-in key which is known
  to this function. If a key exists in the key storage with this
  identifier, the data from the storage will be used.
  (any other error)
  Any other error is propagated to the function that requested the key.
  Common errors include:
  - #PSA_ERROR_NOT_PERMITTED: the key exists but the requested owner
  is not allowed to access it.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_psa_platform_get_builtin_key(key_id := input_key_id; lifetime := input_lifetime; slot_number := input_slot_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L702) · [crypto_extra.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L746)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_360db81ae8f258fa).

- [`crypto\mbedtls_svc_key_id_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L9987)

  Check whether a key identifier is null.

  **Результат:** Non-zero if the key identifier is null, zero otherwise.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_svc_key_id_is_null(key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_values.h:2467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2467) · [crypto_values.h:2473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2473)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3a0af4db5208e93b).

- [`crypto\psa_get_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L9628)

  Retrieve the algorithm policy from key attributes.

  **Результат:** The algorithm stored in the attribute structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_get_key_algorithm(attributes := input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L293) · [crypto.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0008358dd250b106).

- [`crypto\psa_get_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L13576)

  Retrieve the attributes of a key.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Фрагмент исходного примера:**

  ```c
   * function demonstrates how each piece can be recovered from (key, alg).
   */
  static void aead_info(psa_key_id_t key, psa_algorithm_t alg)
  {
      psa_key_attributes_t attr = PSA_KEY_ATTRIBUTES_INIT;
      (void) psa_get_key_attributes(key, &attr);
      psa_key_type_t key_type = psa_get_key_type(&attr);
      size_t key_bits = psa_get_key_bits(&attr);
      psa_algorithm_t base_alg = PSA_ALG_AEAD_WITH_DEFAULT_LENGTH_TAG(alg);
      size_t tag_len = PSA_AEAD_TAG_LENGTH(key_type, key_bits, alg);

      const char *type_str = key_type == PSA_KEY_TYPE_AES ? "AES"
                           : key_type == PSA_KEY_TYPE_CHACHA20 ? "Chacha"
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [psa_crypto.c:1428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L1428) · [crypto.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_114826106d358049).

- [`crypto\psa_get_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L9703)

  Retrieve the key size from key attributes.

  **Результат:** The key size stored in the attribute structure, in bits.

  **Фрагмент исходного примера:**

  ```c
  static void aead_info(psa_key_id_t key, psa_algorithm_t alg)
  {
      psa_key_attributes_t attr = PSA_KEY_ATTRIBUTES_INIT;
      (void) psa_get_key_attributes(key, &attr);
      psa_key_type_t key_type = psa_get_key_type(&attr);
      size_t key_bits = psa_get_key_bits(&attr);
      psa_algorithm_t base_alg = PSA_ALG_AEAD_WITH_DEFAULT_LENGTH_TAG(alg);
      size_t tag_len = PSA_AEAD_TAG_LENGTH(key_type, key_bits, alg);

      const char *type_str = key_type == PSA_KEY_TYPE_AES ? "AES"
                           : key_type == PSA_KEY_TYPE_CHACHA20 ? "Chacha"
                           : "???";
      const char *base_str = base_alg == PSA_ALG_GCM ? "GCM"
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L353) · [crypto.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3415b31f41f77440).

- [`crypto\psa_get_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L11900)

  Get domain parameters for a key.

  **Результат:** #PSA_SUCCESS \emptydescription

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_get_key_domain_parameters(attributes := input_attributes; data := input_data; data_size := input_data_size; data_length := input_data_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_compat.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L192) · [crypto_compat.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L206)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e2aff8b879fbd621).

- [`crypto\psa_get_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L9635)

  Retrieve the enrollment algorithm policy from key attributes.

  **Результат:** The enrollment algorithm stored in the attribute structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_get_key_enrollment_algorithm(attributes := input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L94) · [crypto_extra.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_48abba759adff268).

- [`crypto\psa_get_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L9617)

  Retrieve the key identifier from key attributes.

  **Результат:** The persistent identifier stored in the attribute structure.
  This value is unspecified if the attribute structure declares
  the key as volatile.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_get_key_id(attributes := input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L199) · [crypto.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ed98d8deed84af08).

- [`crypto\psa_get_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L9646)

  Retrieve the lifetime from key attributes.

  **Результат:** The lifetime value stored in the attribute structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_get_key_lifetime(attributes := input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L214) · [crypto.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L224)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_380511cdc0eb3f2d).

- [`crypto\psa_get_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L11858)

  Retrieve the slot number where a key is stored.

  **Результат:** #PSA_SUCCESS
  The key is located in a secure element, and `*slot_number`
  indicates the slot number that contains it.
  #PSA_ERROR_NOT_PERMITTED
  The caller is not permitted to query the slot number.
  Mbed TLS currently does not return this error.
  #PSA_ERROR_INVALID_ARGUMENT
  The key is not located in a secure element.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_get_key_slot_number(attributes := input_attributes; slot_number := input_slot_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L108) · [crypto_extra.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97b8b9f83e47237b).

- [`crypto\psa_get_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L9657)

  Retrieve the key type from key attributes.

  **Результат:** The key type stored in the attribute structure.

  **Фрагмент исходного примера:**

  ```c
   */
  static void aead_info(psa_key_id_t key, psa_algorithm_t alg)
  {
      psa_key_attributes_t attr = PSA_KEY_ATTRIBUTES_INIT;
      (void) psa_get_key_attributes(key, &attr);
      psa_key_type_t key_type = psa_get_key_type(&attr);
      size_t key_bits = psa_get_key_bits(&attr);
      psa_algorithm_t base_alg = PSA_ALG_AEAD_WITH_DEFAULT_LENGTH_TAG(alg);
      size_t tag_len = PSA_AEAD_TAG_LENGTH(key_type, key_bits, alg);

      const char *type_str = key_type == PSA_KEY_TYPE_AES ? "AES"
                           : key_type == PSA_KEY_TYPE_CHACHA20 ? "Chacha"
                           : "???";
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L341) · [crypto.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L351)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e05df7dde1aac9a1).

- [`crypto\psa_get_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L9668)

  Retrieve the usage flags from key attributes.

  **Результат:** The usage flags stored in the attribute structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_get_key_usage_flags(attributes := input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L246) · [crypto.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L256)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0809f35f1fac463b).

- [`crypto\psa_key_handle_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L10036)

  Check whether a handle is null.

  **Результат:** Non-zero if the handle is null, zero otherwise.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_handle_is_null(handle := input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_compat.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L35) · [crypto_compat.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_72f6dfe1f4d67421).

- [`crypto\psa_key_id_is_builtin`](../../docs/core_catalog/bindings/crypto.lm2#L10048)

  Test whether a key identifier belongs to the builtin key range.

  **Результат:** 1
  The key identifier is a builtin key identifier.
  0
  The key identifier is not a builtin key identifier.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_id_is_builtin(key_id := input_key_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L687) · [crypto_extra.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L696)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6d432b0170e1b2c7).

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `attributes`, `key`, `key_id`, `source_key`, `target_key`, `handle` | `attributes` задаёт новый или импортируемый ключ. `source_key` — исходный ID; `target_key`/`key`/`handle` принимает созданный ID там, где параметр является выходным указателем. |
| `data`, `data_size`, `data_length` | Import читает байты ключа; export заполняет буфер с `data_size` байтов и сообщает `data_length`. |
| `custom`, `custom_data`, `custom_data_length`, `params`, `params_data_length` | Дополнительные параметры generation передаются в формате выбранного алгоритма с отдельной длиной в байтах. |
| `id1`, `id2`, `unused`, `usage_flags` | ID сравниваются как идентификаторы ключа/владельца; `usage_flags` задаёт разрешённые операции. |
| APR: `key`, `rec`, `f`, `p` | `rec` описывает создаваемый ключ, `f` выбирает crypto context, `p` — pool; `key` принимает объект APR `key`. |

- [`crypto\crypto_key`](../../docs/core_catalog/bindings/crypto.lm2#L234)

  Create a key from the provided secret or passphrase. The key is cleaned up when the context is cleaned, and may be reused with multiple encryption or decryption operations.

  **Результат:** Returns APR_ENOKEY if the pass phrase is missing or empty, or if a backend
  error occurred while generating the key. APR_ENOCIPHER if the type or mode
  is not supported by the particular backend. APR_EKEYTYPE if the key type is
  not known. APR_EPADDING if padding was requested but is not supported.
  APR_ENOTIMPL if not implemented.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_key(key := input_key; rec := input_rec; f := input_f; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L297) · [apr_crypto.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L313)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e6b57c375184449b).

- [`crypto\mbedtls_key_owner_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L9884)

  Compare two key owner identifiers.

  **Результат:** Non-zero if the two key owner identifiers are equal, zero otherwise.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_key_owner_id_equal(id1 := input_id1; id2 := input_id2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_platform.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_platform.h#L50) · [crypto_platform.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_platform.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2856c5b742064b40).

- [`crypto\mbedtls_psa_register_se_key`](../../docs/core_catalog/bindings/crypto.lm2#L9692)

  Register a key that is already present in a secure element.

  **Результат:** #PSA_SUCCESS
  The key was successfully registered.
  Note that depending on the design of the driver, this may or may
  not guarantee that a key actually exists in the designated slot
  and is compatible with the specified attributes.
  #PSA_ERROR_ALREADY_EXISTS
  There is already a key with the identifier specified in
  #PSA_ERROR_NOT_SUPPORTED
  The secure element driver for the specified lifetime does not
  support registering a key.
  #PSA_ERROR_INVALID_ARGUMENT
  The identifier in `attributes` is invalid, namely the identifier is
  not in the user range, or
  #PSA_ERROR_NOT_PERMITTED
  The caller is not authorized to register the specified key slot.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_psa_register_se_key(attributes := input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L177) · [crypto_extra.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_17204c5a05764cda).

- [`crypto\mbedtls_svc_key_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L9945)

  Compare two key identifiers.

  **Результат:** Non-zero if the two key identifier are equal, zero otherwise.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_svc_key_id_equal(id1 := input_id1; id2 := input_id2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_values.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2454) · [crypto_values.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2d8d2f0ed911306f).

- [`crypto\mbedtls_svc_key_id_make`](../../docs/core_catalog/bindings/crypto.lm2#L20600)

  Utility to initialize a key identifier at runtime.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_svc_key_id_make(unused := input_unused; key_id := input_key_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_values.h:2441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2441) · [crypto_values.h:2446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2446)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d339486c2b186c34).

- [`crypto\psa_clear_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L21767)

  Remove the slot number attribute from a key attribute structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_clear_key_slot_number(attributes := input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L165) · [crypto_extra.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7ba8dea76774ea30).

- [`crypto\psa_copy_key`](../../docs/core_catalog/bindings/crypto.lm2#L13128)

  Make a copy of a key.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_INVALID_ARGUMENT
  The lifetime or identifier in `attributes` are invalid, or
  the policy constraints on the source and specified in
  #PSA_ERROR_NOT_PERMITTED
  The source key does not have the #PSA_KEY_USAGE_COPY usage flag, or
  the source key is not exportable and its lifetime does not
  allow copying it to the target's lifetime.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_copy_key(source_key := input_source_key; attributes := input_attributes; target_key := input_target_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L439) · [crypto.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L527)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_56379ca82025008b).

- [`crypto\psa_export_key`](../../docs/core_catalog/bindings/crypto.lm2#L13652)

  Export a key in binary format.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED
  The key does not have the #PSA_KEY_USAGE_EXPORT flag.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `data` buffer is too small. You can determine a
  sufficient buffer size by calling
  #PSA_EXPORT_KEY_OUTPUT_SIZE(`type`, `bits`)
  where `type` is the key type
  and `bits` is the key size in bits.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_export_key(key := input_key; data := input_data; data_size := input_data_size; data_length := input_data_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L668) · [crypto.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_36428e07a814dc8a).

- [`crypto\psa_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L13670)

  Export a public key or the public part of a key pair in binary format.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  The key is neither a public key nor a key pair.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `data` buffer is too small. You can determine a
  sufficient buffer size by calling
  #PSA_EXPORT_KEY_OUTPUT_SIZE(#PSA_KEY_TYPE_PUBLIC_KEY_OF_KEY_PAIR(`type`), `bits`)
  where `type` is the key type
  and `bits` is the key size in bits.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_export_public_key(key := input_key; data := input_data; data_size := input_data_size; data_length := input_data_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L761) · [crypto.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L831)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3f32d77fd54bfc62).

- [`crypto\psa_extend_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L21797)

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_extend_key_usage_flags(usage_flags := input_usage_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_struct.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L383)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c6d82173d48f20e).

- [`crypto\psa_generate_key`](../../docs/core_catalog/bindings/crypto.lm2#L11882)

  Generate a key or key pair.

  **Результат:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_generate_key(attributes := input_attributes; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:4199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4199) · [crypto.h:4247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4247)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5eab350cca19aac6).

- [`crypto\psa_generate_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L11728)

  Generate a key or key pair using custom production parameters.

  **Результат:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_generate_key_custom(attributes := input_attributes; custom := input_custom; custom_data := input_custom_data; custom_data_length := input_custom_data_length; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:4250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4250) · [crypto.h:4300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4300)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d3d09de78b4b7f7a).

- [`crypto\psa_generate_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L11661)

  Generate a key or key pair using custom production parameters.

  **Результат:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_generate_key_ext(attributes := input_attributes; params := input_params; params_data_length := input_params_data_length; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:4312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4312) · [crypto.h:4357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4357)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f6ddab44e2b96875).

- [`crypto\psa_import_key`](../../docs/core_catalog/bindings/crypto.lm2#L11696)

  Import a key in binary format.

  **Результат:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_NOT_SUPPORTED
  The key type or key size is not supported, either by the
  implementation in general or in this particular persistent location.
  #PSA_ERROR_INVALID_ARGUMENT
  The key attributes, as a whole, are invalid, or
  the key data is not correctly formatted, or
  the size in `attributes` is nonzero and does not match the size
  of the key data.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Фрагмент исходного примера:**

  ```c
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  }

  /* prepare operation */
  psa_mac_operation_t op = PSA_MAC_OPERATION_INIT;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L590) · [crypto.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L661)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8a9a7e5029f3f69e).

- [`crypto\psa_open_key`](../../docs/core_catalog/bindings/crypto.lm2#L13600)

  Open a handle to an existing persistent key.

  **Результат:** #PSA_SUCCESS
  Success. The application can now use the value of `*handle`
  to access the key.
  #PSA_ERROR_INSUFFICIENT_MEMORY
  The implementation does not have sufficient resources to open the
  key. This can be due to reaching an implementation limit on the
  number of open keys, the number of open key handles, or available
  memory.
  #PSA_ERROR_DOES_NOT_EXIST
  There is no persistent key with key identifier `key.`
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_PERMITTED
  The specified key exists, but the application does not have the
  permission to access it. Note that this specification does not
  define any way to create such a key, but it may be possible
  through implementation-specific means.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_open_key(key := input_key; handle := input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_compat.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L46) · [crypto_compat.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_175459306a2ac958).

- [`crypto\psa_purge_key`](../../docs/core_catalog/bindings/crypto.lm2#L9976)

  Remove non-essential copies of key material from memory.

  **Результат:** #PSA_SUCCESS
  The key material will have been removed from memory if it is not
  currently required.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_purge_key(key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L416) · [crypto.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L437)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b3272164aee9fc17).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `attributes`, `key`, `owner` | Объект `attributes` получает свойства PSA `key`; `owner` задаёт владельца service ID ключа. |
| `alg`, `alg2`, `bits`, `type`, `usage_flags` | Алгоритмы, разрядность ключа в битах, тип и разрешённые операции задаются соответствующими PSA constants. |
| `lifetime`, `slot_number`, `data`, `data_length` | `lifetime`/slot выбирают хранилище; параметры группы передаются буфером с длиной в байтах. |

- [`crypto\mbedtls_set_key_owner_id`](../../docs/core_catalog/bindings/crypto.lm2#L19675)

  Set the owner identifier of a key.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_set_key_owner_id(attributes := input_attributes; owner := input_owner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L152) · [crypto.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L166)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_921becc629760384).

- [`crypto\psa_set_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L19712)

  Declare the permitted algorithm policy for a key.

  **Фрагмент исходного примера:**

  ```c
  psa_key_attributes_t attributes = PSA_KEY_ATTRIBUTES_INIT;
  psa_key_id_t key = 0;

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L259) · [crypto.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L289)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6308fe37ce21fcce).

- [`crypto\psa_set_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L19792)

  Declare the size of a key.

  **Фрагмент исходного примера:**

  ```c

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L324) · [crypto.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L338)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b1f5095376cf0030).

- [`crypto\psa_set_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L19767)

  Set domain parameters for a key.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_NOT_SUPPORTED \emptydescription

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_set_key_domain_parameters(attributes := input_attributes; type := input_type; data := input_data; data_length := input_data_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_compat.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L164) · [crypto_compat.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L180)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a8ee265c43da89e3).

- [`crypto\psa_set_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L19701)

  Declare the enrollment algorithm for a key.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_set_key_enrollment_algorithm(attributes := input_attributes; alg2 := input_alg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L68) · [crypto_extra.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c721f788f7ae8d9).

- [`crypto\psa_set_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L19688)

  Declare a key as persistent and set its key identifier.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_set_key_id(attributes := input_attributes; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L124) · [crypto.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ffebab96f87c574).

- [`crypto\psa_set_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L19725)

  Set the location of a persistent key.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_set_key_lifetime(attributes := input_attributes; lifetime := input_lifetime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L170) · [crypto.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L196)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_78a813d9f2ede865).

- [`crypto\psa_set_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L19737)

  Choose the slot number where a key is stored.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_set_key_slot_number(attributes := input_attributes; slot_number := input_slot_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L134) · [crypto_extra.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L157)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8f3143edf734a7dc).

- [`crypto\psa_set_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L19749)

  Declare the type of a key.

  **Фрагмент исходного примера:**

  ```c
  psa_key_id_t key = 0;

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L306) · [crypto.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L320)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2f72625e999e0a93).

- [`crypto\psa_set_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L19779)

  Declare usage flags for a key.

  **Фрагмент исходного примера:**

  ```c

  psa_key_attributes_t attributes = PSA_KEY_ATTRIBUTES_INIT;
  psa_key_id_t key = 0;

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L227) · [crypto.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L243)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7c563c077f97f186).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`handle` закрывается через `psa_close_key`; `key` уничтожается через `psa_destroy_key`. Это разные операции над `handle` и самим ключом.

- [`crypto\psa_close_key`](../../docs/core_catalog/bindings/crypto.lm2#L10025)

  Close a key handle.

  **Результат:** #PSA_SUCCESS
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_close_key(handle := input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_compat.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L109) · [crypto_compat.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dfd2c111724eb6f1).

- [`crypto\psa_destroy_key`](../../docs/core_catalog/bindings/crypto.lm2#L9967)

  Destroy a key.

  **Результат:** #PSA_SUCCESS
  #PSA_ERROR_NOT_PERMITTED
  The key cannot be erased because it is
  read-only, either due to a policy or due to physical restrictions.
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_COMMUNICATION_FAILURE
  There was a failure in communication with the cryptoprocessor.
  The key material may still be present in the cryptoprocessor.
  #PSA_ERROR_DATA_INVALID
  This error is typically a result of either storage corruption on a
  cleartext storage backend, or an attempt to read data that was
  written by an incompatible version of the library.
  #PSA_ERROR_STORAGE_FAILURE
  The storage is corrupted. Implementations shall make a best effort
  to erase key material even in this stage, however applications
  should be aware that it may be impossible to guarantee that the
  key material is not recoverable in such cases.
  #PSA_ERROR_CORRUPTION_DETECTED
  An unexpected condition which is not a storage corruption or
  a communication failure occurred. The cryptoprocessor may have
  been compromised.
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Фрагмент исходного примера:**

  ```c
      PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
      print_buf("msg2", out, out_len);

  exit:
      psa_mac_abort(&op);   // needed on error, harmless on success
      psa_destroy_key(key);
      mbedtls_platform_zeroize(out, sizeof(out));

      return status;
  }

  int main(void)
  {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L532) · [crypto.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d116f3a57e2e9c8).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

Init-функции не принимают аргументов и возвращают пустое значение `attributes`/policy. `attributes` в reset — изменяемый объект, чьи свойства сбрасываются.

- [`crypto\psa_key_attributes_init`](../../docs/core_catalog/bindings/crypto.lm2#L20710)

  Return an initial value for a key attributes structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_attributes_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L120) · [crypto.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_25848a56a473e3c9).

- [`crypto\psa_key_policy_init`](../../docs/core_catalog/bindings/crypto.lm2#L20648)

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_policy_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_struct.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_498dc6b67f4b294c).

- [`crypto\psa_reset_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L21773)

  Reset a key attribute structure to a freshly initialized state.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_reset_key_attributes(attributes := input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L396) · [crypto.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L408)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_51fc337a8a649b25).

<a id="purpose-encapsulation"></a>
## Инкапсуляция ключей

Encapsulation получает общий секрет и передаваемое сообщение; decapsulation восстанавливает секрет по этому сообщению и закрытому ключу.

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `pk`, `sk` | Keypair записывает открытый/секретный ключ; encapsulate читает `pk`, decapsulate читает `sk`. |
| `ct`, `ss` | Encapsulate записывает ciphertext `ct` и общий секрет `ss`; decapsulate читает `ct` и восстанавливает `ss`. |
| `seed` | `seed` задаёт детерминированное создание пары или encapsulation; его размер зависит от выбранного варианта и операции. |
| publickeybytes / secretkeybytes / ciphertextbytes / sharedsecretbytes / seedbytes | Эти запросы вызываются без аргументов и возвращают число байтов для своего семейства. |

- [`crypto\crypto_kem_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7000)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_ciphertextbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ed5b587a38202c0c).

- [`crypto\crypto_kem_dec`](../../docs/core_catalog/bindings/crypto.lm2#L3295)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_dec(ss := input_ss; ct := input_ct; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cf7dc0358fbc897f).

- [`crypto\crypto_kem_enc`](../../docs/core_catalog/bindings/crypto.lm2#L4402)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_enc(ct := input_ct; ss := input_ss; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2ce5feaa4a4b782f).

- [`crypto\crypto_kem_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L1843)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_keypair(pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5de46926a51e1e7f).

- [`crypto\crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7005)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_ciphertextbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem_mlkem768.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b748aa34f98f4f3d).

- [`crypto\crypto_kem_mlkem768_dec`](../../docs/core_catalog/bindings/crypto.lm2#L4939)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_dec(ss := input_ss; ct := input_ct; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem_mlkem768.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7a6c23682ed7acc3).

- [`crypto\crypto_kem_mlkem768_enc`](../../docs/core_catalog/bindings/crypto.lm2#L4899)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_enc(ct := input_ct; ss := input_ss; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem_mlkem768.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_73cc8b943eab5831).

- [`crypto\crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L4885)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_enc_deterministic(ct := input_ct; ss := input_ss; pk := input_pk; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem_mlkem768.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_103a5f7c66edaf53).

- [`crypto\crypto_kem_mlkem768_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4925)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_keypair(pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem_mlkem768.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0fdce1470adf3ae8).

- [`crypto\crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7010)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_publickeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem_mlkem768.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c8c3cd9a31e69ae).

- [`crypto\crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7015)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_secretkeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem_mlkem768.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b8596708f69e6302).

- [`crypto\crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4913)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem_mlkem768.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f34c612a1c149b22).

- [`crypto\crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7020)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem_mlkem768.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96bec7459757ed16).

- [`crypto\crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7025)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_sharedsecretbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem_mlkem768.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b0608a8673f2283a).

- [`crypto\crypto_kem_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6085)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_60c050c7625725ca).

- [`crypto\crypto_kem_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7030)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_publickeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_26e1642efecc152f).

- [`crypto\crypto_kem_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7035)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_secretkeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b4c08504ed965d12).

- [`crypto\crypto_kem_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4436)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4b8e12107d1e6f3b).

- [`crypto\crypto_kem_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7040)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_baa304d239a9b5b6).

- [`crypto\crypto_kem_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7045)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_sharedsecretbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_386499b5508372e1).

- [`crypto\crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7050)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_ciphertextbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem_xwing.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bf8bf6376330ead4).

- [`crypto\crypto_kem_xwing_dec`](../../docs/core_catalog/bindings/crypto.lm2#L5009)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_dec(ss := input_ss; ct := input_ct; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem_xwing.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e249b994dbd2e30a).

- [`crypto\crypto_kem_xwing_enc`](../../docs/core_catalog/bindings/crypto.lm2#L4969)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_enc(ct := input_ct; ss := input_ss; pk := input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem_xwing.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c14754f4454be148).

- [`crypto\crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L4955)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_enc_deterministic(ct := input_ct; ss := input_ss; pk := input_pk; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem_xwing.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_083a3b5cf25a3772).

- [`crypto\crypto_kem_xwing_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4995)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_keypair(pk := input_pk; sk := input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem_xwing.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_955b1af980cf9e49).

- [`crypto\crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7055)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_publickeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem_xwing.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5f5bcde4486fcaab).

- [`crypto\crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7060)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_secretkeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem_xwing.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_384428c86de8222f).

- [`crypto\crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4983)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_seed_keypair(pk := input_pk; sk := input_sk; seed := input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kem_xwing.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c44e11a3866f420b).

- [`crypto\crypto_kem_xwing_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7065)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem_xwing.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L33)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_93c3381bc75052d7).

- [`crypto\crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7070)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_sharedsecretbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kem_xwing.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_39ab17741e8e32c1).

<a id="purpose-key-wrap"></a>
## Упаковка ключей

Key wrapping защищает материал ключа для хранения или передачи под другим ключом.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `cipher`, `key`, `keybits`, `is_wrap` | NIST-KW context подготавливается ключом упаковки; `keybits` — биты, `is_wrap` выбирает подготовку для wrap или unwrap. |
| `mode`, `input`, `in_len` | `mode` выбирает KW либо KWP; `input` содержит упаковываемые или распаковываемые байты, `in_len` — их число. |
| `output`, `out_size`, `out_len` | Выходной буфер имеет `out_size` байтов; `out_len` принимает длину полученного ключевого материала или упаковки. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_nist_kw_free`](../../docs/core_catalog/bindings/crypto.lm2#L21456)

  This function releases and clears the specified key wrapping context and underlying cipher sub-context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nist_kw.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/nist_kw.c#L100) · [nist_kw.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fec3a4431fd517da).

- [`crypto\mbedtls_nist_kw_init`](../../docs/core_catalog/bindings/crypto.lm2#L21463)

  This function initializes the specified key wrapping context to make references valid and prepare the context for mbedtls_nist_kw_setkey() or mbedtls_nist_kw_free().

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nist_kw.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/nist_kw.c#L43) · [nist_kw.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4348fb2694c57fc2).

- [`crypto\mbedtls_nist_kw_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10224)

  The key wrapping checkup routine.

  **Результат:** `0` on success.
  `1` on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nist_kw.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L153) · [nist_kw.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e823aa7929f9da55).

- [`crypto\mbedtls_nist_kw_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L17895)

  This function initializes the key wrapping context set in the ctx parameter and sets the encryption key.

  **Результат:** `0` on success.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` for any invalid input.
  `MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE` for 128-bit block ciphers
  which are not supported.
  cipher-specific error code on failure of the underlying cipher.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_setkey(ctx := input_ctx; cipher := input_cipher; key := input_key; keybits := input_keybits; is_wrap := input_is_wrap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nist_kw.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L69) · [nist_kw.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_829d6f6424cb7fd6).

- [`crypto\mbedtls_nist_kw_unwrap`](../../docs/core_catalog/bindings/crypto.lm2#L17925)

  This function decrypts a buffer using key wrapping.

  **Результат:** `0` on success.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` for invalid input length.
  `MBEDTLS_ERR_CIPHER_AUTH_FAILED` for verification failure of the ciphertext.
  cipher-specific error code on failure of the underlying cipher.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_unwrap(ctx := input_ctx; mode := input_mode; input := input_input; in_len := input_in_len; output := input_output; out_len := input_out_len; out_size := input_out_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nist_kw.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/nist_kw.c#L319) · [nist_kw.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L124)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ca0270b9300e4117).

- [`crypto\mbedtls_nist_kw_wrap`](../../docs/core_catalog/bindings/crypto.lm2#L17943)

  This function encrypts a buffer using key wrapping.

  **Результат:** `0` on success.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` for invalid input length.
  cipher-specific error code on failure of the underlying cipher.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_wrap(ctx := input_ctx; mode := input_mode; input := input_input; in_len := input_in_len; output := input_output; out_len := input_out_len; out_size := input_out_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [nist_kw.c:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/nist_kw.c#L125) · [nist_kw.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L99)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d87a0427be11e322).

<a id="purpose-big-integers"></a>
## Многословная арифметика

Большие числа хранятся несколькими машинными словами; функции выполняют арифметику, сравнение и преобразование представления.

### Операции над рабочим состоянием

Следующие методы выполняют действия над состоянием и данными выбранного семейства.

| Аргументы | Назначение и применение |
| --- | --- |
| `X`, `A`, `B`, `Y`, `b`, `z`, `G`, `min` | MPI-объекты и целочисленные операнды. `X`/`G` принимает результат соответствующей арифметической операции; copy использует отдельные `X` и `Y`. |
| `Q`, `R`, `E`, `N`, `prec_RR` | Div записывает частное `Q` и остаток R; exp_mod получает показатель `E`, модуль `N` и необязательный кеш `prec_RR`. |
| `buf`, `buflen`, `olen`, `s`, `radix`, `fin` | Двоичное представление передаётся байтами; string/file использует `radix` 2…16. `olen` принимает требуемую/записанную длину строкового результата. |
| `size`, `nblimbs`, `nbits`, `f_rng`, `p_rng`, `flags` | `size` для binary/random — байты, `nbits` — биты, `nblimbs` — число внутренних limbs. Генерация передаёт RNG вместе с состоянием. |
| `swap`, `r`, `ret`, `verbose` | `swap` управляет conditional `swap`; r/`ret` принимает результат отдельных проверок, `verbose` включает вывод результатов самопроверки. |
| `count`, `p`, `fout` | `count` — число битов сдвига MPI. В `write_file` строка `p` задаёт префикс, `fout` — поток вывода; при `fout = NULL` используется стандартный вывод. |

- [`crypto\mbedtls_mpi_add_abs`](../../docs/core_catalog/bindings/crypto.lm2#L17528)

  Perform an unsigned addition of MPIs: X = |A| + |B|

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_add_abs(X := input_X; A := input_A; B := input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1002) · [bignum.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L685)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fcea906db8a0f111).

- [`crypto\mbedtls_mpi_add_int`](../../docs/core_catalog/bindings/crypto.lm2#L17422)

  Perform a signed addition of an MPI and an integer: X = A + b

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_add_int(X := input_X; A := input_A; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1163) · [bignum.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_748c10f26a48f6fa).

- [`crypto\mbedtls_mpi_add_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17538)

  Perform a signed addition of MPIs: X = A + B

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_add_mpi(X := input_X; A := input_A; B := input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1147) · [bignum.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L714)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1373396492825af).

- [`crypto\mbedtls_mpi_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L9449)

  Return the number of bits up to and including the most significant bit of value `1.`

  **Результат:** The number of bits up to and including the most
  significant bit of value `1.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_bitlen(X := input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L475) · [bignum.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5feb1e07ff2962e4).

- [`crypto\mbedtls_mpi_cmp_abs`](../../docs/core_catalog/bindings/crypto.lm2#L9430)

  Compare the absolute values of two MPIs.

  **Результат:** `1` if `|X|` is greater than `|Y|`.
  \c -1 if `|X|` is lesser than `|Y|`.
  `0` if `|X|` is equal to `|Y|`.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_cmp_abs(X := input_X; Y := input_Y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L896) · [bignum.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L631)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_355462bba370480f).

- [`crypto\mbedtls_mpi_cmp_int`](../../docs/core_catalog/bindings/crypto.lm2#L11182)

  Compare an MPI with an integer.

  **Результат:** `1` if `X` is greater than `z.`
  \c -1 if `X` is lesser than `z.`
  `0` if `X` is equal to `z.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_cmp_int(X := input_X; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L986) · [bignum.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L673)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7a36eed3e5225042).

- [`crypto\mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L9438)

  Compare two MPIs.

  **Результат:** `1` if `X` is greater than `Y.`
  \c -1 if `X` is lesser than `Y.`
  `0` if `X` is equal to `Y.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_cmp_mpi(X := input_X; Y := input_Y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L937) · [bignum.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L643)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_11dec85cdef97aea).

- [`crypto\mbedtls_mpi_copy`](../../docs/core_catalog/bindings/crypto.lm2#L17388)

  Make a copy of an MPI.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_copy(X := input_X; Y := input_Y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L299) · [bignum.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L293)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d339b68b0049f6d8).

- [`crypto\mbedtls_mpi_div_int`](../../docs/core_catalog/bindings/crypto.lm2#L17730)

  Perform a division with remainder of an MPI by an integer: A = Q * b + R

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `b` equals zero.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_div_int(Q := input_Q; R := input_R; A := input_A; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1518) · [bignum.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0aa474c5b82a2387).

- [`crypto\mbedtls_mpi_div_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17709)

  Perform a division with remainder of two MPIs: A = Q * B + R

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `B` equals zero.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_div_mpi(Q := input_Q; R := input_R; A := input_A; B := input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1395) · [bignum.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L802)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_95c298c7455e792f).

- [`crypto\mbedtls_mpi_exp_mod`](../../docs/core_catalog/bindings/crypto.lm2#L17459)

  Perform a modular exponentiation: X = A^E mod N

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `N` is negative or
  even, or if `E` is negative.
  Another negative error code on different kinds of failures.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_exp_mod(X := input_X; A := input_A; E := input_E; N := input_N; prec_RR := input_prec_RR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L883) · [bignum.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L910)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dfe2b618e3f3969d).

- [`crypto\mbedtls_mpi_fill_random`](../../docs/core_catalog/bindings/crypto.lm2#L17855)

  Fill an MPI with a number of random bytes.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_fill_random(X := input_X; size := input_size; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L914) · [bignum.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L931)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f937120edb841216).

- [`crypto\mbedtls_mpi_gcd`](../../docs/core_catalog/bindings/crypto.lm2#L17495)

  Compute the greatest common divisor: G = gcd(A, B)

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_gcd(G := input_G; A := input_A; B := input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1821) · [bignum.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L973)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d0883fb0a8ea18b6).

- [`crypto\mbedtls_mpi_gen_prime`](../../docs/core_catalog/bindings/crypto.lm2#L17836)

  Generate a prime number.

  **Результат:** `0` if successful, in which case `X` holds a
  probably prime number.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `nbits` is not between

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_gen_prime(X := input_X; nbits := input_nbits; flags := input_flags; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L1050) · [bignum.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L1069)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_35b605587a604d9c).

- [`crypto\mbedtls_mpi_grow`](../../docs/core_catalog/bindings/crypto.lm2#L17787)

  Enlarge an MPI to the specified number of limbs.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_grow(X := input_X; nblimbs := input_nblimbs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L206) · [bignum.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e415d9c160193b5d).

- [`crypto\mbedtls_mpi_inv_mod`](../../docs/core_catalog/bindings/crypto.lm2#L17588)

  Compute the modular inverse: X = A^-1 mod N

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `N` is less than
  or equal to one.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE if `A` has no modular
  inverse with respect to `N.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_inv_mod(X := input_X; A := input_A; N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L2037) · [bignum.h:988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L988)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_39abd6dfe857908b).

- [`crypto\mbedtls_mpi_lsb`](../../docs/core_catalog/bindings/crypto.lm2#L9456)

  Return the number of bits of value `0` before the least significant bit of value `1.`

  **Результат:** The number of bits of value `0` before the least significant
  bit of value `1` in `X.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_lsb(X := input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L459) · [bignum.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_402fde8346fad707).

- [`crypto\mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/bindings/crypto.lm2#L11139)

  Check if an MPI is less than the other in constant time.

  **Результат:** 0 on success.
  MBEDTLS_ERR_MPI_BAD_INPUT_DATA if the allocated length of
  the two input MPIs is not the same.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_lt_mpi_ct(X := input_X; Y := input_Y; ret := input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L54) · [bignum.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L655)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e81ccefa0a9816b7).

- [`crypto\mbedtls_mpi_mod_int`](../../docs/core_catalog/bindings/crypto.lm2#L17873)

  Perform a modular reduction with respect to an integer. r = A mod b

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `b` equals zero.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE if `b` is negative.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mod_int(r := input_r; A := input_A; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1562) · [bignum.h:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e41074092fd2a68).

- [`crypto\mbedtls_mpi_mod_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17512)

  Perform a modular reduction. R = A mod B

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `B` equals zero.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE if `B` is negative.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mod_mpi(R := input_R; A := input_A; B := input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1536) · [bignum.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L844)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_69b8f440943f256d).

- [`crypto\mbedtls_mpi_mul_int`](../../docs/core_catalog/bindings/crypto.lm2#L17405)

  Perform a multiplication of an MPI with an unsigned integer: X = A * b

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mul_int(X := input_X; A := input_A; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1255) · [bignum.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L786)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7ea1952a7d2e5e40).

- [`crypto\mbedtls_mpi_mul_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17548)

  Perform a multiplication of two MPIs: X = A * B

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mul_mpi(X := input_X; A := input_A; B := input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1195) · [bignum.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f5c3a1b797c2bb96).

- [`crypto\mbedtls_mpi_random`](../../docs/core_catalog/bindings/crypto.lm2#L17655)

  Generate a random number uniformly in a range.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `min` or `N` is invalid
  or if they are incompatible.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE if the implementation was
  unable to find a suitable value within a limited number
  of attempts. This has a negligible probability if `N`
  is significantly larger than `min`, which is the case
  for all usual cryptographic applications.
  Another negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_random(X := input_X; min := input_min; N := input_N; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L935) · [bignum.h:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d0004d38eab3071).

- [`crypto\mbedtls_mpi_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L17605)

  Import an MPI from unsigned big endian binary data.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_binary(X := input_X; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L819) · [bignum.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L539)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c99ded3319ba39eb).

- [`crypto\mbedtls_mpi_read_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L17615)

  Import X from unsigned binary data, little endian

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_binary_le(X := input_X; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L792) · [bignum.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c41d10f3b4b15ba4).

- [`crypto\mbedtls_mpi_read_file`](../../docs/core_catalog/bindings/crypto.lm2#L17688)

  Read an MPI from a line in an opened file.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if the file read buffer
  is too small.
  Another negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_file(X := input_X; radix := input_radix; fin := input_fin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L702) · [bignum.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L497)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1d0d0f622aa706d).

- [`crypto\mbedtls_mpi_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L17671)

  Import an MPI from an ASCII string.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_string(X := input_X; radix := input_radix; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L515) · [bignum.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L459)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eda49634a1978efa).

- [`crypto\mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/bindings/crypto.lm2#L17748)

  Perform a safe conditional swap which doesn't reveal whether the condition was true or not.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_safe_cond_swap(X := input_X; Y := input_Y; swap := input_swap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L143) · [bignum.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L346)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6df9453e93f4c975).

- [`crypto\mbedtls_mpi_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10217)

  Checkup routine

  **Результат:** 0 if successful, or 1 if the test failed

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L2409) · [bignum.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L1075)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b1aae2e1518969bf).

- [`crypto\mbedtls_mpi_shift_l`](../../docs/core_catalog/bindings/crypto.lm2#L17764)

  Perform a left-shift on an MPI: X <<= count

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_shift_l(X := input_X; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L863) · [bignum.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L605)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a92c77cf6ad3d8c6).

- [`crypto\mbedtls_mpi_shift_r`](../../docs/core_catalog/bindings/crypto.lm2#L17773)

  Perform a right-shift on an MPI: X >>= count

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_shift_r(X := input_X; count := input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L885) · [bignum.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L619)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_03df24a06517df84).

- [`crypto\mbedtls_mpi_shrink`](../../docs/core_catalog/bindings/crypto.lm2#L17796)

  This function resizes an MPI downwards, keeping at least the specified number of limbs.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed
  (this can only happen when resizing up).
  Another negative error code on other kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_shrink(X := input_X; nblimbs := input_nblimbs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L236) · [bignum.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L276)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91bb33584b4ca1fd).

- [`crypto\mbedtls_mpi_sub_abs`](../../docs/core_catalog/bindings/crypto.lm2#L17558)

  Perform an unsigned subtraction of MPIs: X = |A| - |B|

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE if `B` is greater than `A.`
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_sub_abs(X := input_X; A := input_A; B := input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1063) · [bignum.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_12bf815d3a417183).

- [`crypto\mbedtls_mpi_sub_int`](../../docs/core_catalog/bindings/crypto.lm2#L17432)

  Perform a signed subtraction of an MPI and an integer: X = A - b

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_sub_int(X := input_X; A := input_A; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1179) · [bignum.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L756)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_45056d62ff61be83).

- [`crypto\mbedtls_mpi_sub_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L17568)

  Perform a signed subtraction of MPIs: X = A - B

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_sub_mpi(X := input_X; A := input_A; B := input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:1155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1155) · [bignum.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L728)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4cf3d2014a6af0f9).

- [`crypto\mbedtls_mpi_swap`](../../docs/core_catalog/bindings/crypto.lm2#L21430)

  Swap the contents of two MPIs.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_swap(X := input_X; Y := input_Y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L346) · [bignum.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L308)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_495c914916ec23a3).

- [`crypto\mbedtls_mpi_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L11157)

  Export X into unsigned binary data, big endian. Always fills the whole buffer, which will start with zeros if the number is smaller.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if `buf` isn't
  large enough to hold the value of `X.`
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_binary(X := input_X; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L854) · [bignum.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3eee7ac833f79937).

- [`crypto\mbedtls_mpi_write_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L11168)

  Export X into unsigned binary data, little endian. Always fills the whole buffer, which will end with zeros if the number is smaller.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if `buf` isn't
  large enough to hold the value of `X.`
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_binary_le(X := input_X; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L845) · [bignum.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L587)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_04ff0c35135e84d1).

- [`crypto\mbedtls_mpi_write_file`](../../docs/core_catalog/bindings/crypto.lm2#L10342)

  Export an MPI into an opened file.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_file(p := input_p; X := input_X; radix := input_radix; fout := input_fout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L747) · [bignum.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L520)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93d7c3d5d675dfa3).

- [`crypto\mbedtls_mpi_write_string`](../../docs/core_catalog/bindings/crypto.lm2#L11227)

  Export an MPI to an ASCII string.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if the target buffer `buf`
  is too small to hold the value of `X` in the desired base.
  In this case, `*olen` is nonetheless updated to contain the
  size of `buf` required for a successful call.
  Another negative error code on different kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_string(X := input_X; radix := input_radix; buf := input_buf; buflen := input_buflen; olen := input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L617) · [bignum.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f8b6b4045787fa3d).

### Завершение и освобождение

Завершающие операции закрывают обмен или освобождают принадлежащие объекту ресурсы.

`X` — MPI-объект, память которого освобождается `mbedtls_mpi_free`.

- [`crypto\mbedtls_mpi_free`](../../docs/core_catalog/bindings/crypto.lm2#L21440)

  This function frees the components of an MPI context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_free(X := input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L188) · [bignum.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_45da6e3acb2b9ed0).

### Чтение состояния и параметров

Запросы возвращают свойства существующего объекта, размеры и результаты предыдущей работы.

| Аргументы | Назначение и применение |
| --- | --- |
| `X`, `pos` | `X` — проверяемое целое; get_bit возвращает бит с номером `pos`, size — размер двоичного представления в байтах. |
| `rounds`, `f_rng`, `p_rng` | Проверка простоты использует заданное число раундов и RNG с его состоянием. |

- [`crypto\mbedtls_mpi_get_bit`](../../docs/core_catalog/bindings/crypto.lm2#L11242)

  Get a specific bit from an MPI.

  **Результат:** `0` or `1` on success, depending on whether bit `pos`
  of `X` is unset or set.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_get_bit(X := input_X; pos := input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L392) · [bignum.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L387)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e4d914bf8d041c59).

- [`crypto\mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/bindings/crypto.lm2#L11204)

  Miller-Rabin primality test.

  **Результат:** `0` if successful, i.e. `X` is probably prime.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE if `X` is not prime.
  Another negative error code on other kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_is_prime_ext(X := input_X; rounds := input_rounds; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L1009) · [bignum.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L1036)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_59541f0c106566e3).

- [`crypto\mbedtls_mpi_size`](../../docs/core_catalog/bindings/crypto.lm2#L9463)

  Return the total size of an MPI value in bytes.

  **Результат:** The least number of bytes capable of storing
  the absolute value of `X.`

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_size(X := input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L483) · [bignum.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L444)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_565d48b2b8aca765).

### Подготовка и сброс состояния

Создание и инициализация подготавливают рабочее состояние; reset возвращает его к исходной точке выбранного протокола.

`X` — выделенное место под MPI-объект; init подготавливает пустое целое.

- [`crypto\mbedtls_mpi_init`](../../docs/core_catalog/bindings/crypto.lm2#L21446)

  Initialize an MPI context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_init(X := input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L178) · [bignum.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L242)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c25b4836965862f6).

### Настройки и обработчики

Настройки задают параметры дальнейшей работы; callback связывает событие с обработчиком приложения.

| Аргументы | Назначение и применение |
| --- | --- |
| `X`, `z` | Lset записывает целочисленное значение `z` в MPI `X`. |
| `pos`, `val` | `set_bit` задаёт бит `X` с номером `pos`; `val` равен 0 или 1. |

- [`crypto\mbedtls_mpi_lset`](../../docs/core_catalog/bindings/crypto.lm2#L17630)

  Store integer value in MPI.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_lset(X := input_X; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L374) · [bignum.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L375)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9ebac3da49ab2a5).

- [`crypto\mbedtls_mpi_set_bit`](../../docs/core_catalog/bindings/crypto.lm2#L17813)

  Modify a specific bit in an MPI.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_set_bit(X := input_X; pos := input_pos; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [bignum.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L404) · [bignum.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L399)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2ace67c2b0a3affe).

<a id="purpose-session-identity"></a>
## Идентификаторы защищённого сеанса

Эти операции связывают идентификаторы и параметры с конкретным защищённым обменом.

`session` — mbedtls_ssl_session, из которого запрашивается буфер `session` ID.

- [`crypto\char`](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ef39bebe2f5835a0)

  Get the session-id buffer.

  **Результат:** The address of the session-id buffer.

  **Форма вызова:** argument session: parenthesized declarator has no target

  Источник: [ssl.h:2790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2790) · [ssl.h:2797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2797)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ef39bebe2f5835a0).

[Все группы операторов](../operators.ru.md)
